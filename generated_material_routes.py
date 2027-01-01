"""Read-only exact generated-material replay with document-scope authorization."""
from __future__ import annotations

import json
from typing import Any

from flask import jsonify, session


def register_generated_material_route(
    app: Any,
    db: Any,
    *,
    Document: Any,
    GeneratedMaterial: Any,
    login_required: Any,
    can_study_document: Any,
) -> None:
    """Register the existing exact-artifact GET route without owning generation jobs."""

    @app.route(
        "/documents/<int:document_id>/materials/<int:material_id>",
        methods=["GET"],
    )
    @login_required
    def get_generated_material(document_id, material_id):
        """Return one exact ready artifact the current student is allowed to replay."""
        user_id = session.get("user_id")
        document = db.session.get(Document, document_id)
        if not user_id or not can_study_document(user_id, document):
            return jsonify({"error": "Document not found"}), 404
        if not document.document_content_id:
            return jsonify({"error": "Document has no generated material"}), 404

        material = db.session.get(GeneratedMaterial, material_id)
        if not material or material.status != "ready" or not material.payload:
            return jsonify({"error": "Study material not found"}), 404
        if material.document_content_id != document.document_content_id:
            return jsonify({"error": "Study material not found"}), 404

        if material.scope == "private":
            if material.owner_user_id != user_id or document.user_id != user_id:
                return jsonify({"error": "Study material not found"}), 404
        elif material.scope == "shared":
            if material.owner_user_id is not None:
                return jsonify({"error": "Study material not found"}), 404
            if not can_study_document(user_id, document):
                return jsonify({"error": "Study material not found"}), 404
        else:
            return jsonify({"error": "Study material not found"}), 404

        return jsonify({
            "material_id": material.id,
            "type": material.material_type,
            "status": material.status,
            "parameters": material.generation_parameters or {},
            "payload": json.loads(material.payload),
            # Only owner-private artifacts are eligible for private client caching.
            "private_to_current_user": bool(
                material.scope == "private"
                and material.owner_user_id == user_id
                and document.user_id == user_id
            ),
        }), 200
