"""Runtime and registration contracts for exact generated-material replay."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from types import ModuleType, SimpleNamespace

from flask import Flask

from generated_material_routes import register_generated_material_route
from route_registry import register_generated_material_route as register_from_registry


ROOT = Path(__file__).resolve().parents[1]
APP_SOURCE = (ROOT / "app.py").read_text(encoding="utf-8")
REGISTRY_SOURCE = (ROOT / "route_registry.py").read_text(encoding="utf-8")


def _build_route(*, can_study=True):
    app = Flask("prepza-generated-material-contract")
    app.secret_key = "generated-material-contract"
    document = SimpleNamespace(
        id=7, user_id=1, document_content_id=11, is_removed=False
    )
    material = SimpleNamespace(
        id=19,
        status="ready",
        payload=json.dumps({"summary": "Existing study summary"}),
        document_content_id=11,
        scope="private",
        owner_user_id=1,
        material_type="summary",
        generation_parameters={"source": "fixture"},
    )

    class DocumentModel:
        pass

    class GeneratedMaterialModel:
        pass

    class FakeSession:
        def __init__(self):
            self.lookups = []

        def get(self, model, item_id):
            self.lookups.append((model, item_id))
            if model is DocumentModel and item_id == document.id:
                return document
            if model is GeneratedMaterialModel and item_id == material.id:
                return material
            return None

    db = SimpleNamespace(session=FakeSession())

    def login_required(view):
        view._login_guarded = True
        return view

    register_generated_material_route(
        app,
        db,
        Document=DocumentModel,
        GeneratedMaterial=GeneratedMaterialModel,
        login_required=login_required,
        can_study_document=lambda user_id, selected: (
            can_study and selected is document and not selected.is_removed
        ),
    )
    return app, document, material, db, DocumentModel, GeneratedMaterialModel


def test_generated_material_route_preserves_path_method_login_guard_and_payload():
    app, _, _, db, DocumentModel, GeneratedMaterialModel = _build_route()
    route = app.url_map.iter_rules()
    matching = [
        rule for rule in route
        if rule.rule == "/documents/<int:document_id>/materials/<int:material_id>"
    ]

    assert len(matching) == 1
    assert matching[0].endpoint == "get_generated_material"
    assert matching[0].methods - {"HEAD", "OPTIONS"} == {"GET"}
    assert app.view_functions["get_generated_material"]._login_guarded is True

    client = app.test_client()
    with client.session_transaction() as cookie_session:
        cookie_session["user_id"] = 1
    response = client.get("/documents/7/materials/19")

    assert response.status_code == 200
    assert response.get_json() == {
        "material_id": 19,
        "type": "summary",
        "status": "ready",
        "parameters": {"source": "fixture"},
        "payload": {"summary": "Existing study summary"},
        "private_to_current_user": True,
    }
    assert db.session.lookups == [(DocumentModel, 7), (GeneratedMaterialModel, 19)]


def test_generated_material_route_hides_documents_the_viewer_cannot_study():
    app, _, _, db, _, _ = _build_route(can_study=False)
    client = app.test_client()
    with client.session_transaction() as cookie_session:
        cookie_session["user_id"] = 1

    response = client.get("/documents/7/materials/19")

    assert response.status_code == 404
    assert response.get_json() == {"error": "Document not found"}
    assert len(db.session.lookups) == 1


def test_app_delegates_generated_material_route_to_its_feature_module():
    assert "def get_generated_material(" not in APP_SOURCE
    assert "from generated_material_routes import register_generated_material_route as register" in REGISTRY_SOURCE
    registration = APP_SOURCE.index("register_generated_material_route(")
    permission_helper = APP_SOURCE.index("def _can_study_document(")
    reader_registration = APP_SOURCE.index("register_document_reader_routes(")
    assert permission_helper < registration < reader_registration


def test_generated_material_route_registry_forwards_explicit_dependencies(monkeypatch):
    app = Flask("prepza-generated-material-registry-contract")
    db = object()
    Document = object()
    GeneratedMaterial = object()
    login_required = object()
    can_study_document = object()
    calls = {}
    module = ModuleType("generated_material_routes")

    def register(target_app, target_db, **dependencies):
        calls["args"] = (target_app, target_db, dependencies)

    module.register_generated_material_route = register
    monkeypatch.setitem(sys.modules, "generated_material_routes", module)

    register_from_registry(
        app,
        db,
        Document=Document,
        GeneratedMaterial=GeneratedMaterial,
        login_required=login_required,
        can_study_document=can_study_document,
    )

    assert calls["args"] == (
        app,
        db,
        {
            "Document": Document,
            "GeneratedMaterial": GeneratedMaterial,
            "login_required": login_required,
            "can_study_document": can_study_document,
        },
    )


def test_generated_material_route_enforces_private_and_shared_scope_matrix():
    cases = [
        ("owner-shared", True, 1, "shared", None, 11, "ready", '{"summary": "Shared"}', 200, False),
        ("cohort-shared", True, 2, "shared", None, 11, "ready", '{"summary": "Cohort"}', 200, False),
        ("unapproved-cohort-shared", False, 2, "shared", None, 11, "ready", '{"summary": "Unapproved"}', 404, None),
        ("foreign-private", True, 2, "private", 2, 11, "ready", '{"summary": "Private"}', 404, None),
        ("wrong-content", True, 1, "private", 1, 99, "ready", '{"summary": "Wrong"}', 404, None),
        ("not-ready", True, 1, "private", 1, 11, "processing", '{"summary": "Pending"}', 404, None),
        ("empty-payload", True, 1, "private", 1, 11, "ready", "", 404, None),
        ("unavailable-document", False, 1, "private", 1, 11, "ready", '{"summary": "Hidden"}', 404, None),
        ("removed-document", True, 1, "private", 1, 11, "ready", '{"summary": "Removed"}', 404, None),
    ]

    for (
        case_name, can_study, document_owner, scope, material_owner,
        content_id, status, payload, expected_status, expected_private,
    ) in cases:
        app, document, material, _, _, _ = _build_route(can_study=can_study)
        document.user_id = document_owner
        document.is_removed = case_name == "removed-document"
        material.scope = scope
        material.owner_user_id = material_owner
        material.document_content_id = content_id
        material.status = status
        material.payload = payload

        client = app.test_client()
        with client.session_transaction() as cookie_session:
            cookie_session["user_id"] = 1

        response = client.get("/documents/7/materials/19")
        assert response.status_code == expected_status, case_name
        if expected_status == 200:
            body = response.get_json()
            assert body["private_to_current_user"] is expected_private, case_name
            assert body["payload"] == json.loads(payload), case_name
        else:
            expected_error = (
                "Document not found"
                if case_name in {"unavailable-document", "unapproved-cohort-shared", "removed-document"}
                else "Study material not found"
            )
            assert response.get_json() == {"error": expected_error}, case_name
