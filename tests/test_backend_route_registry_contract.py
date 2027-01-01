from __future__ import annotations

import sys
from pathlib import Path
from types import ModuleType

from flask import Blueprint, Flask

from route_registry import (
    register_ambassador_routes,
    register_document_reader_routes,
    register_foundation_routes,
    register_student_subscription_routes,
    register_student_payment_history_route,
    register_admin_audit_routes,
    register_e2ee_key_backup_routes,
    register_paystack_callback_route,
    register_chat_read_routes,
    register_message_request_routes,
)

ROOT = Path(__file__).resolve().parents[1]
APP_SOURCE = (ROOT / "app.py").read_text(encoding="utf-8")
REGISTRY_SOURCE = (ROOT / "route_registry.py").read_text(encoding="utf-8")


def test_app_delegates_foundation_route_registration_in_original_order() -> None:
    assert "from route_registry import (" in APP_SOURCE
    assert "register_foundation_routes(app, db)" in APP_SOURCE
    assert "register_usage_billing(app, db)" not in APP_SOURCE
    assert "register_ai_economics(app, db)" not in APP_SOURCE
    assert "kokoro_control.register(app)" not in APP_SOURCE

    expected = (
        "kokoro_control.register(app)",
        "register_usage_billing(app, db)",
        "register_ai_economics(app, db)",
        "register_organisation_billing(app, db)",
        "register_discovery(app, db)",
        "register_b2b_campaign_finance(app, db)",
        "register_b2b_admin_routes(app, db)",
        "register_b2b_campaign_payments(app, db)",
        "register_b2b_organisation_portal(app, db)",
    )
    positions = [REGISTRY_SOURCE.index(item) for item in expected]
    assert positions == sorted(positions)


def test_foundation_route_registry_preserves_registration_order_and_blueprint(monkeypatch) -> None:
    app = Flask("prepza-route-registry-contract")
    order: list[str] = []
    module_specs = (
        ("kokoro_control", "register", "kokoro_control"),
        ("usage_billing", "register_usage_billing", "usage_billing"),
        ("ai_economics", "register_ai_economics", "ai_economics"),
        ("organisation_billing", "register_organisation_billing", "organisation_billing"),
        ("discovery_billing", "register_discovery", "discovery"),
        ("b2b_campaign_finance", "register_b2b_campaign_finance", "b2b_campaign_finance"),
        ("b2b_admin_routes", "register_b2b_admin_routes", "b2b_admin_routes"),
        ("b2b_campaign_payments", "register_b2b_campaign_payments", "b2b_campaign_payments"),
        ("b2b_organisation_portal", "register_b2b_organisation_portal", "b2b_organisation_portal"),
    )

    for module_name, function_name, label in module_specs:
        module = ModuleType(module_name)
        if module_name == "kokoro_control":
            def register(target_app, label=label):
                order.append(label)
                blueprint = Blueprint("kokoro_control", __name__, url_prefix="/internal/kokoro")
                blueprint.add_url_rule("/jobs/claim", endpoint="claim", view_func=lambda: "")
                target_app.register_blueprint(blueprint)
            module.register = register
        else:
            def register(target_app, _db, label=label):
                order.append(label)
                target_app.add_url_rule(
                    f"/contract/{label}",
                    endpoint=f"contract_{label}",
                    view_func=lambda: "",
                )
            setattr(module, function_name, register)
        monkeypatch.setitem(sys.modules, module_name, module)

    register_foundation_routes(app, object())

    assert order == [spec[2] for spec in module_specs]
    assert "kokoro_control" in app.blueprints
    assert any(rule.rule == "/internal/kokoro/jobs/claim" for rule in app.url_map.iter_rules())
    assert len(list(app.url_map.iter_rules())) == 10


def test_app_delegates_all_later_route_registrations_to_registry_in_order() -> None:
    expected_calls = (
        "_student_order_helpers, _student_subscription_billing = register_account_billing_routes(",
        "register_public_shell_route(",
        "register_academic_catalog_route(",
        "register_notification_feature_routes(",
        "register_e2ee_key_backup_routes(app, db, UserKey, require_csrf)",
        "register_opportunity_feature_routes(",
        "register_chat_feature_routes(",
        "register_admin_audit_routes(app, db, AuditLog, User, require_admin)",
        "register_control_feature_routes(",
        "register_admin_reconciled_routes(app)",
        "register_runtime_feature_routes(",
    )
    positions = [APP_SOURCE.index(item) for item in expected_calls]
    assert positions == sorted(positions)

    expected_functions = (
        "register_account_billing_routes",
        "register_public_shell_route",
        "register_academic_catalog_route",
        "register_notification_feature_routes",
        "register_e2ee_key_backup_routes",
        "register_opportunity_feature_routes",
        "register_chat_feature_routes",
        "register_admin_audit_routes",
        "register_control_feature_routes",
        "register_admin_reconciled_routes",
        "register_runtime_feature_routes",
    )
    for function_name in expected_functions:
        assert f"def {function_name}(" in REGISTRY_SOURCE

    for direct_call in (
        "register_email_otp(app",
        "register_admin_operations(app",
        "register_infrastructure_monitoring(",
        "register_public_shell_routes(app",
        "register_academic_catalog_routes(app",
        "register_notification_routes(app",
        "register_opportunity_runtime(app",
        "register_e2ee_chat_routes(app",
        "register_control_routes(",
        "register_offline_activity_routes(app",
        "register_e2ee_production_hardening(app",
        "register_shop_routes(app",
        "register_study_retrieval_routes(app",
        "register_request_observability(app",
    ):
        assert direct_call not in APP_SOURCE



def test_ambassador_routes_are_owned_by_the_feature_module_in_original_order() -> None:
    assert "register_ambassador_routes(" in APP_SOURCE
    assert "def ambassador_apply(" not in APP_SOURCE
    assert "def ambassador_request_payout(" not in APP_SOURCE
    assert "AMBASSADOR_PAYOUT_DESTINATION_REGEX" not in APP_SOURCE
    assert "def get_ambassador_settings(" in APP_SOURCE
    assert "def compute_ambassador_tier(" in APP_SOURCE
    assert "def generate_referral_code(" in APP_SOURCE
    assert "from ambassador_routes import register_ambassador_routes as register" in REGISTRY_SOURCE

    expected_calls = (
        "register_notification_preference_routes(",
        "register_ambassador_routes(",
        "register_opportunity_feature_routes(",
    )
    positions = [APP_SOURCE.rindex(call) for call in expected_calls]
    assert positions == sorted(positions)


def test_ambassador_route_registry_preserves_paths_methods_and_security_decorators() -> None:
    app = Flask("prepza-ambassador-route-contract")
    limiter_calls: list[tuple[str, str]] = []
    csrf_calls: list[str] = []

    class RecordingLimiter:
        def limit(self, rule: str):
            def decorate(view):
                limiter_calls.append((view.__name__, rule))
                return view
            return decorate

    def require_csrf(view):
        csrf_calls.append(view.__name__)
        return view

    register_ambassador_routes(
        app,
        object(),
        User=object(),
        Ambassador=object(),
        Referral=object(),
        AmbassadorPayout=object(),
        limiter=RecordingLimiter(),
        require_csrf=require_csrf,
        base_url="https://prepza.example",
        get_ambassador_settings=lambda: {},
        compute_ambassador_tier=lambda *_: (1, 10),
        generate_referral_code=lambda *_: "PREPZA123",
    )

    routes = {
        rule.endpoint: (rule.rule, frozenset(rule.methods - {"HEAD", "OPTIONS"}))
        for rule in app.url_map.iter_rules()
        if rule.endpoint != "static"
    }
    assert routes == {
        "ambassador_apply": ("/ambassador/apply", frozenset({"POST"})),
        "ambassador_status": ("/ambassador/status", frozenset({"GET"})),
        "ambassador_dashboard": ("/ambassador/dashboard", frozenset({"GET"})),
        "ambassador_referral_qr": ("/ambassador/referral-qr", frozenset({"GET"})),
        "ambassador_referrals": ("/ambassador/referrals", frozenset({"GET"})),
        "ambassador_payouts": ("/ambassador/payouts", frozenset({"GET"})),
        "ambassador_request_payout": ("/ambassador/payouts/request", frozenset({"POST"})),
    }
    assert limiter_calls == [
        ("ambassador_apply", "5 per hour"),
        ("ambassador_request_payout", "5 per hour"),
    ]
    assert csrf_calls == ["ambassador_apply", "ambassador_request_payout"]



def test_launch_wiring_audit_tracks_the_ambassador_route_module_owner() -> None:
    launch_wiring = (ROOT / "tools" / "verify_launch_wiring.py").read_text(encoding="utf-8")
    assert 'AMBASSADOR_ROUTES = ROOT / "ambassador_routes.py"' in launch_wiring
    assert '"register_ambassador_routes("' in launch_wiring
    assert "if AMBASSADOR_ROUTES.exists():" in launch_wiring
    assert '@app.route("/ambassador/referral-qr")' in launch_wiring



def test_document_reader_routes_are_owned_by_the_feature_module_at_the_original_registration_point() -> None:
    assert "register_document_reader_routes(" in APP_SOURCE
    assert "def get_document_reading(" not in APP_SOURCE
    assert "def save_document_reading(" not in APP_SOURCE
    assert "def render_document_reading_page(" not in APP_SOURCE
    assert "def _get_studyable_document(" in APP_SOURCE
    assert "def _document_reader_watermark(" in APP_SOURCE
    assert "from document_reader_routes import register_document_reader_routes as register" in REGISTRY_SOURCE

    registration = APP_SOURCE.rindex("register_document_reader_routes(")
    helper = APP_SOURCE.index("def _get_studyable_document(")
    next_document_route = APP_SOURCE.index('@app.route("/documents/<int:document_id>", methods=["PATCH"])')
    assert helper < registration < next_document_route


def test_document_reader_registry_forwards_explicit_dependencies(monkeypatch) -> None:
    app = Flask("prepza-document-reader-registry-contract")
    db = object()
    dependencies = {
        "DocumentReadingProgress": object(),
        "require_csrf": object(),
        "get_studyable_document": object(),
        "document_reader_watermark": object(),
        "fetch_private_file_bytes": object(),
        "render_watermarked_page": object(),
    }
    calls = {}
    module = ModuleType("document_reader_routes")

    def register(target_app, target_db, **kwargs):
        calls["args"] = (target_app, target_db)
        calls["kwargs"] = kwargs

    module.register_document_reader_routes = register
    monkeypatch.setitem(sys.modules, "document_reader_routes", module)

    register_document_reader_routes(app, db, **dependencies)

    assert calls == {"args": (app, db), "kwargs": dependencies}



def test_student_subscription_routes_are_owned_by_the_feature_module_at_the_original_registration_point() -> None:
    assert "register_student_subscription_routes(" in APP_SOURCE
    assert "def subscription_plans(" not in APP_SOURCE
    assert "def subscription_status(" not in APP_SOURCE
    assert "def subscription_upgrade(" not in APP_SOURCE
    assert "from student_subscription_routes import register_student_subscription_routes as register" in REGISTRY_SOURCE

    registration = APP_SOURCE.index("register_student_subscription_routes(")
    ambassador = APP_SOURCE.index("register_ambassador_routes(", registration)
    assert registration < ambassador


def test_student_subscription_route_registry_forwards_explicit_dependencies(monkeypatch) -> None:
    app = Flask("prepza-student-subscription-registry-contract")
    db = object()
    dependencies = {
        "User": object(),
        "Payment": object(),
        "limiter": object(),
        "get_remote_address": object(),
        "require_csrf": object(),
        "get_user_subscription_status": object(),
        "create_paystack_transaction": object(),
        "student_order_helpers": object(),
    }
    calls = {}
    module = ModuleType("student_subscription_routes")

    def register(target_app, target_db, **kwargs):
        calls["args"] = (target_app, target_db)
        calls["kwargs"] = kwargs

    module.register_student_subscription_routes = register
    monkeypatch.setitem(sys.modules, "student_subscription_routes", module)

    register_student_subscription_routes(app, db, **dependencies)

    assert calls == {"args": (app, db), "kwargs": dependencies}

def test_student_payment_history_route_is_owned_by_feature_module_at_original_position() -> None:
    assert "register_student_payment_history_route(app, Payment)" in APP_SOURCE
    assert "def payment_history(" not in APP_SOURCE
    assert "from student_payment_history_routes import register_student_payment_history_route as register" in REGISTRY_SOURCE

    registration = APP_SOURCE.index("register_student_payment_history_route(app, Payment)")
    document_routes = APP_SOURCE.index("ALLOWED_DOCUMENT_EXTENSIONS =", registration)
    assert registration < document_routes


def test_student_payment_history_route_registry_forwards_explicit_dependencies(monkeypatch) -> None:
    app = Flask("prepza-student-payment-history-registry-contract")
    Payment = object()
    calls = {}
    module = ModuleType("student_payment_history_routes")

    def register(target_app, target_payment):
        calls["args"] = (target_app, target_payment)

    module.register_student_payment_history_route = register
    monkeypatch.setitem(sys.modules, "student_payment_history_routes", module)

    register_student_payment_history_route(app, Payment)

    assert calls == {"args": (app, Payment)}


def test_admin_audit_route_is_module_owned_at_its_original_registration_point() -> None:
    assert "register_admin_audit_routes(app, db, AuditLog, User, require_admin)" in APP_SOURCE
    assert "def admin_list_audit_logs(" not in APP_SOURCE
    assert "from admin_audit_routes import register_admin_audit_routes as register" in REGISTRY_SOURCE

    helper = APP_SOURCE.index("def log_admin_action(")
    registration = APP_SOURCE.index("register_admin_audit_routes(app, db, AuditLog, User, require_admin)")
    control_routes = APP_SOURCE.index("register_control_feature_routes(app,")
    assert helper < registration < control_routes


def test_admin_audit_route_registry_forwards_explicit_dependencies(monkeypatch) -> None:
    app = Flask("prepza-admin-audit-registry-contract")
    db = object()
    AuditLog = object()
    User = object()
    require_admin = object()
    calls = {}
    module = ModuleType("admin_audit_routes")

    def register(target_app, target_db, target_audit_log, target_user, target_guard):
        calls["args"] = (target_app, target_db, target_audit_log, target_user, target_guard)

    module.register_admin_audit_routes = register
    monkeypatch.setitem(sys.modules, "admin_audit_routes", module)

    register_admin_audit_routes(app, db, AuditLog, User, require_admin)

    assert calls["args"] == (app, db, AuditLog, User, require_admin)



def test_paystack_callback_route_is_owned_by_feature_module_and_preserves_redirect_contract(monkeypatch) -> None:
    app = Flask("prepza-paystack-callback-route-contract")
    sync_payment_status = lambda reference: None
    calls = {}
    module = ModuleType("paystack_callback_routes")

    def register(target_app, sync_paystack_payment_status):
        calls["args"] = (target_app, sync_paystack_payment_status)
        @target_app.get("/payment/paystack/callback")
        def paystack_callback():
            from flask import redirect, request
            reference = request.args.get("reference") or request.args.get("trxref")
            status = "error"
            if reference:
                payment = sync_paystack_payment_status(reference)
                status = payment.status if payment else "error"
            return redirect(f"/?payment_status={status}")

    module.register_paystack_callback_route = register
    monkeypatch.setitem(sys.modules, "paystack_callback_routes", module)

    register_paystack_callback_route(app, sync_payment_status)

    assert calls["args"] == (app, sync_payment_status)
    routes = {
        rule.endpoint: (rule.rule, frozenset(rule.methods - {"HEAD", "OPTIONS"}))
        for rule in app.url_map.iter_rules()
        if rule.endpoint != "static"
    }
    assert routes == {
        "paystack_callback": ("/payment/paystack/callback", frozenset({"GET"})),
    }



def test_legacy_mindmap_alias_resolves_the_canonical_generation_feature() -> None:
    """The legacy /mindmap alias must resolve the same canonical material type."""
    route_start = APP_SOURCE.index(
        '@app.route("/documents/<int:document_id>/mindmap", methods=["POST"])'
    )
    route_end = APP_SOURCE.index(
        '@app.route("/documents/<int:document_id>/tutor")',
        route_start,
    )
    route_source = APP_SOURCE[route_start:route_end]

    assert '_resolve_material_generation("mind_map", content, user_id, parameters)' in route_source
    assert '_resolve_material_generation(mind_map, content, user_id, parameters)' not in route_source



def test_e2ee_key_backup_routes_are_module_owned_at_the_original_registration_point() -> None:
    assert "register_e2ee_key_backup_routes(app, db, UserKey, require_csrf)" in APP_SOURCE
    assert "def upload_key_backup(" not in APP_SOURCE
    assert "def get_key_backup(" not in APP_SOURCE
    assert "USER_KEY_BACKUP_BLOB_MAX_LEN" not in APP_SOURCE
    assert "from e2ee_key_backup_routes import register_e2ee_key_backup_routes as register" in REGISTRY_SOURCE

    registration = APP_SOURCE.index("register_e2ee_key_backup_routes(app, db, UserKey, require_csrf)")
    next_library_route = APP_SOURCE.index('@app.route("/library/my-purchases")')
    assert registration < next_library_route


def test_e2ee_key_backup_route_registry_forwards_explicit_dependencies(monkeypatch) -> None:
    app = Flask("prepza-e2ee-key-backup-registry-contract")
    db = object()
    UserKey = object()
    require_csrf = object()
    calls = {}
    module = ModuleType("e2ee_key_backup_routes")

    def register(target_app, target_db, target_user_key, target_require_csrf):
        calls["args"] = (target_app, target_db, target_user_key, target_require_csrf)

    module.register_e2ee_key_backup_routes = register
    monkeypatch.setitem(sys.modules, "e2ee_key_backup_routes", module)

    register_e2ee_key_backup_routes(app, db, UserKey, require_csrf)

    assert calls["args"] == (app, db, UserKey, require_csrf)



def test_chat_read_route_registry_forwards_explicit_dependencies_unchanged(monkeypatch) -> None:
    app = Flask("prepza-chat-read-registry-contract")
    message_model = object()
    get_chat_or_404 = object()
    serialize_detail = object()
    serialize_message = object()
    page_size = 37
    calls = {}
    module = ModuleType("chat_read_routes")

    def register(target_app, **dependencies):
        calls["app"] = target_app
        calls["dependencies"] = dependencies
        target_app.add_url_rule(
            "/registry-contract/chat-read",
            endpoint="registry_contract_chat_read",
            view_func=lambda: "registered",
        )

    module.register_chat_read_routes = register
    monkeypatch.setitem(sys.modules, "chat_read_routes", module)

    register_chat_read_routes(
        app,
        Message=message_model,
        chat_page_size=page_size,
        get_chat_or_404=get_chat_or_404,
        serialize_conversation_detail=serialize_detail,
        serialize_chat_message=serialize_message,
    )

    assert calls["app"] is app
    assert calls["dependencies"] == {
        "Message": message_model,
        "chat_page_size": page_size,
        "get_chat_or_404": get_chat_or_404,
        "serialize_conversation_detail": serialize_detail,
        "serialize_chat_message": serialize_message,
    }
    registered = {
        rule.endpoint: rule.rule
        for rule in app.url_map.iter_rules()
        if rule.endpoint != "static"
    }
    assert registered == {
        "registry_contract_chat_read": "/registry-contract/chat-read",
    }



def test_message_request_routes_are_owned_by_the_feature_module_at_original_position() -> None:
    assert "register_message_request_routes(" in APP_SOURCE
    assert "def list_message_requests(" not in APP_SOURCE
    assert "def accept_message_request(" not in APP_SOURCE
    assert "def decline_message_request(" not in APP_SOURCE
    assert "from message_request_routes import register_message_request_routes as register" in REGISTRY_SOURCE

    registration = APP_SOURCE.index("register_message_request_routes(")
    chats_route = APP_SOURCE.index('@app.get("/chats")', registration)
    assert registration < chats_route


def test_message_request_registry_forwards_dependencies_and_registers_exact_routes(monkeypatch) -> None:
    app = Flask("prepza-message-request-registry-contract")
    dependencies = {
        "db": object(),
        "Conversation": object(),
        "ConversationParticipant": object(),
        "User": object(),
        "Message": object(),
        "require_csrf": object(),
        "display_name": object(),
        "active_participant": object(),
        "datetime": object(),
    }
    calls = {}
    module = ModuleType("message_request_routes")

    def register(target_app, **kwargs):
        calls["app"] = target_app
        calls["dependencies"] = kwargs
        target_app.add_url_rule("/message-requests", endpoint="list_message_requests", view_func=lambda: "")
        target_app.add_url_rule("/chats/<int:conversation_id>/accept-request", endpoint="accept_message_request", view_func=lambda conversation_id: "", methods=["POST"])
        target_app.add_url_rule("/chats/<int:conversation_id>/decline-request", endpoint="decline_message_request", view_func=lambda conversation_id: "", methods=["POST"])

    module.register_message_request_routes = register
    monkeypatch.setitem(sys.modules, "message_request_routes", module)

    register_message_request_routes(app, **dependencies)

    assert calls == {"app": app, "dependencies": dependencies}
    routes = {
        rule.endpoint: (rule.rule, frozenset(rule.methods - {"HEAD", "OPTIONS"}))
        for rule in app.url_map.iter_rules()
        if rule.endpoint != "static"
    }
    assert routes == {
        "list_message_requests": ("/message-requests", frozenset({"GET"})),
        "accept_message_request": ("/chats/<int:conversation_id>/accept-request", frozenset({"POST"})),
        "decline_message_request": ("/chats/<int:conversation_id>/decline-request", frozenset({"POST"})),
    }


PROFILE_SOURCE = (ROOT / "frontend" / "src" / "screens" / "profile" / "ProfileScreen.tsx").read_text(encoding="utf-8")
ADMIN_AMBASSADOR_SOURCE = (ROOT / "admin_reconciled_ambassadors.py").read_text(encoding="utf-8")


def test_ambassador_program_is_opt_in_and_hidden_from_student_profile() -> None:
    assert '"enabled": os.getenv("PREPZA_AMBASSADOR_ENABLED", "false").strip().lower() in ("1", "true", "yes") and settings.get("ambassador_program_enabled", "true") == "true"' in APP_SOURCE
    assert "if raw_ref_code and isinstance(raw_ref_code, str) and get_ambassador_settings()[\"enabled\"]:" in APP_SOURCE
    assert "Ambassador Program" not in PROFILE_SOURCE


def test_ambassador_mutation_endpoints_are_paused_for_launch() -> None:
    mutation_endpoints = (
        "admin_approve_ambassador",
        "admin_reject_ambassador",
        "admin_suspend_ambassador",
        "admin_reinstate_ambassador",
        "admin_approve_ambassador_payout",
        "admin_reject_ambassador_payout",
        "admin_sync_ambassador_payout_status",
    )
    for endpoint in mutation_endpoints:
        start = ADMIN_AMBASSADOR_SOURCE.index(f"def {endpoint}(")
        body = ADMIN_AMBASSADOR_SOURCE[start:ADMIN_AMBASSADOR_SOURCE.find("\\n@app.route", start + 1) if ADMIN_AMBASSADOR_SOURCE.find("\\n@app.route", start + 1) >= 0 else len(ADMIN_AMBASSADOR_SOURCE)]
        assert 'if not get_ambassador_settings()["enabled"]:' in body, endpoint


def test_student_ambassador_application_and_payout_request_are_disabled() -> None:
    app = Flask("prepza-ambassador-launch-pause")
    app.secret_key = "test-only"

    class RecordingLimiter:
        def limit(self, _rule):
            return lambda view: view

    register_ambassador_routes(
        app,
        object(),
        User=object(),
        Ambassador=object(),
        Referral=object(),
        AmbassadorPayout=object(),
        limiter=RecordingLimiter(),
        require_csrf=lambda view: view,
        base_url="https://prepza.example",
        get_ambassador_settings=lambda: {"enabled": False},
        compute_ambassador_tier=lambda *_: (1, 10),
        generate_referral_code=lambda *_: "PREPZA123",
    )

    client = app.test_client()
    with client.session_transaction() as session:
        session["user_id"] = 42

    application = client.post("/ambassador/apply")
    payout = client.post(
        "/ambassador/payouts/request",
        json={
            "payout_destination": "+254700000000",
            "recipient_first_name": "Test",
            "recipient_last_name": "Student",
        },
    )

    assert application.status_code == 503
    assert payout.status_code == 503
