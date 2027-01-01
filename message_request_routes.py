"""Pending one-to-one message-request HTTP routes.

This module intentionally excludes chat creation, message writes, E2EE,
attachments and realtime dispatch.
"""
from __future__ import annotations

from typing import Any

from flask import jsonify, session


def register_message_request_routes(
    app: Any,
    *,
    db: Any,
    Conversation: Any,
    ConversationParticipant: Any,
    User: Any,
    Message: Any,
    require_csrf: Any,
    display_name: Any,
    active_participant: Any,
    datetime: Any,
) -> None:
    """Register the existing request list, accept and decline endpoints."""

    @app.get("/message-requests")
    def list_message_requests():
        """List pending 1:1 message requests addressed to the current user."""
        user_id = session.get("user_id")
        if not user_id:
            return jsonify({"error": "Not logged in"}), 401

        conversations = (
            Conversation.query
            .join(
                ConversationParticipant,
                ConversationParticipant.conversation_id == Conversation.id,
            )
            .filter(
                ConversationParticipant.user_id == user_id,
                ConversationParticipant.left_at.is_(None),
                Conversation.is_group.is_(False),
                Conversation.status == "pending",
                Conversation.created_by != user_id,
            )
            .order_by(Conversation.created_at.desc(), Conversation.id.desc())
            .all()
        )

        requests = []
        for conversation in conversations:
            requester = db.session.get(User, conversation.created_by)
            if not requester or requester.is_suspended:
                continue
            requests.append({
                "conversation_id": conversation.id,
                "requester_id": requester.id,
                "requester_display_name": display_name(requester),
                "has_message": Message.query.filter_by(
                    conversation_id=conversation.id
                ).first() is not None,
                "created_at": conversation.created_at.isoformat()
                if conversation.created_at else None,
            })
        return jsonify({"requests": requests})

    @app.post("/chats/<int:conversation_id>/accept-request")
    @require_csrf
    def accept_message_request(conversation_id):
        user_id = session.get("user_id")
        if not user_id:
            return jsonify({"error": "Not logged in"}), 401

        conversation = db.session.get(Conversation, conversation_id)
        if (
            not conversation
            or conversation.is_group
            or conversation.status != "pending"
            or conversation.created_by == user_id
            or not active_participant(conversation_id, user_id)
        ):
            return jsonify({"error": "Message request not found"}), 404

        conversation.status = "accepted"
        conversation.updated_at = datetime.utcnow()
        db.session.commit()
        return jsonify({"id": conversation.id, "status": "accepted"})

    @app.post("/chats/<int:conversation_id>/decline-request")
    @require_csrf
    def decline_message_request(conversation_id):
        user_id = session.get("user_id")
        if not user_id:
            return jsonify({"error": "Not logged in"}), 401

        conversation = db.session.get(Conversation, conversation_id)
        if (
            not conversation
            or conversation.is_group
            or conversation.status != "pending"
            or conversation.created_by == user_id
            or not active_participant(conversation_id, user_id)
        ):
            return jsonify({"error": "Message request not found"}), 404

        ConversationParticipant.query.filter_by(
            conversation_id=conversation.id
        ).delete(synchronize_session=False)
        Message.query.filter_by(conversation_id=conversation.id).delete(
            synchronize_session=False
        )
        db.session.delete(conversation)
        db.session.commit()
        return jsonify({"status": "declined"})
