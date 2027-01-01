"""Early route registration for platform, billing and B2B feature modules.

These route modules own their endpoint implementations. This registry keeps
registration order explicit without making app.py import each feature module.
"""
from __future__ import annotations

from typing import Any


def register_foundation_routes(app: Any, db: Any) -> None:
    """Register infrastructure, usage, economics, discovery and B2B routes."""
    import kokoro_control
    from usage_billing import register_usage_billing
    from ai_economics import register_ai_economics
    from organisation_billing import register_organisation_billing
    from discovery_billing import register_discovery
    from b2b_campaign_finance import register_b2b_campaign_finance
    from b2b_admin_routes import register_b2b_admin_routes
    from b2b_campaign_payments import register_b2b_campaign_payments
    from b2b_organisation_portal import register_b2b_organisation_portal

    # Keep the pre-refactor registration order stable: several feature
    # registrations establish schema/config before later route families run.
    kokoro_control.register(app)
    register_usage_billing(app, db)
    register_ai_economics(app, db)
    register_organisation_billing(app, db)
    register_discovery(app, db)
    register_b2b_campaign_finance(app, db)
    register_b2b_admin_routes(app, db)
    register_b2b_campaign_payments(app, db)
    register_b2b_organisation_portal(app, db)


def register_account_billing_routes(
    app: Any,
    db: Any,
    *,
    User: Any,
    SystemSetting: Any,
    require_admin: Any,
    require_csrf: Any,
    limiter: Any,
    DocumentContent: Any,
    AiUsageLog: Any,
    Payment: Any,
    StudyActivityLog: Any,
    StudyTimeLog: Any,
    ContentItem: Any,
    paystack_request: Any,
) -> tuple[Any, Any]:
    """Register authentication, admin operations and student billing routes."""
    from auth_otp import register_email_otp
    from admin_operations import register_admin_operations
    from infrastructure_monitoring import register_infrastructure_monitoring
    from student_orders import register_student_orders
    from student_subscription_billing import register_student_subscription_billing

    register_email_otp(app, db, User, SystemSetting, require_admin, require_csrf, limiter)
    register_admin_operations(app, db, require_admin)
    register_infrastructure_monitoring(
        app, db, require_admin, SystemSetting, User, DocumentContent,
        AiUsageLog, Payment, StudyActivityLog, StudyTimeLog,
    )
    student_order_helpers = register_student_orders(app, db, Payment, ContentItem, User, require_csrf)
    student_subscription_helpers = register_student_subscription_billing(
        app, db, Payment, User, require_csrf, require_admin, paystack_request,
    )
    return student_order_helpers, student_subscription_helpers


def register_public_shell_route(app: Any, db: Any, limiter: Any, sweep_expired_opportunities: Any) -> None:
    from public_shell_routes import register_public_shell_routes

    register_public_shell_routes(app, db, limiter, sweep_expired_opportunities)


def register_academic_catalog_route(app: Any, University: Any, Program: Any) -> None:
    from academic_catalog_routes import register_academic_catalog_routes

    register_academic_catalog_routes(app, University, Program)

def register_notification_feature_routes(app: Any, db: Any, Notification: Any, require_csrf: Any) -> None:
    from notification_routes import register_notification_routes

    register_notification_routes(app, db, Notification, require_csrf)


def register_opportunity_feature_routes(
    app: Any, db: Any, Opportunity: Any, Organisation: Any, User: Any,
    OrganisationMember: Any, require_csrf: Any,
) -> None:
    try:
        from opportunity_runtime import register_opportunity_runtime

        register_opportunity_runtime(app, db, Opportunity, Organisation, User, OrganisationMember, require_csrf)
    except Exception as exc:
        app.logger.exception("Opportunity runtime registration failed: %s", exc)


def register_chat_feature_routes(
    app: Any, db: Any, Conversation: Any, ConversationParticipant: Any, User: Any,
) -> None:
    try:
        from e2ee_chat_models import create_e2ee_models
        ConversationKeyEnvelope = create_e2ee_models(db)
        from e2ee_chat_routes import register_e2ee_chat_routes

        register_e2ee_chat_routes(app, db, Conversation, ConversationParticipant, User, ConversationKeyEnvelope)
        import chat_group_routes  # noqa: F401 - decorator registration
        import chat_interactions  # noqa: F401 - before/after hook registration
    except Exception as exc:
        app.logger.exception("Chat runtime registration failed: %s", exc)


def register_chat_read_routes(
    app: Any,
    *,
    Message: Any,
    chat_page_size: int,
    get_chat_or_404: Any,
    serialize_conversation_detail: Any,
    serialize_chat_message: Any,
) -> None:
    """Register the existing base-chat detail and message-history read routes."""
    from chat_read_routes import register_chat_read_routes as register

    register(
        app,
        Message=Message,
        chat_page_size=chat_page_size,
        get_chat_or_404=get_chat_or_404,
        serialize_conversation_detail=serialize_conversation_detail,
        serialize_chat_message=serialize_chat_message,
    )


def register_e2ee_key_backup_routes(app: Any, db: Any, UserKey: Any, require_csrf: Any) -> None:
    """Register the account-scoped encrypted E2EE key-backup endpoints."""
    from e2ee_key_backup_routes import register_e2ee_key_backup_routes as register

    register(app, db, UserKey, require_csrf)


def register_control_feature_routes(
    app: Any, db: Any, SystemSetting: Any, User: Any, Document: Any,
    DocumentContent: Any, GeneratedMaterial: Any, log_admin_action: Any, limiter: Any,
) -> None:
    from prepza_control import register_control_routes

    register_control_routes(
        app, db, SystemSetting, User, Document, DocumentContent,
        GeneratedMaterial, log_admin_action, limiter,
    )


def register_admin_reconciled_routes(app: Any) -> None:
    """Load the separated admin route modules after their shared dependencies exist."""
    import admin_reconciled_core_a  # noqa: F401 - decorator registration
    import admin_reconciled_core_b  # noqa: F401 - decorator registration
    import admin_reconciled_opportunities  # noqa: F401 - decorator registration
    import admin_reconciled_organisation  # noqa: F401 - decorator registration
    import admin_reconciled_ambassadors  # noqa: F401 - decorator registration


def register_runtime_feature_routes(
    app: Any,
    db: Any,
    *,
    Conversation: Any,
    ConversationParticipant: Any,
    User: Any,
    Payment: Any,
    limiter: Any,
    create_paystack_transaction: Any,
    sync_paystack_payment_status: Any,
    login_required: Any,
    require_csrf: Any,
    require_admin: Any,
    RequestObservabilityEvent: Any,
) -> None:
    """Register late-bound routes after core models and helpers are available."""
    from offline_activity_routes import register_offline_activity_routes
    from e2ee_production_hardening import register_e2ee_production_hardening
    from shop_marketplace import register_shop_routes
    from study_retrieval_routes import register_study_retrieval_routes
    from request_observability import register_request_observability

    register_offline_activity_routes(app, db)
    register_e2ee_production_hardening(app, db, Conversation, ConversationParticipant)
    register_shop_routes(
        app, db, User, Payment, Conversation, ConversationParticipant, limiter,
        create_paystack_transaction, sync_paystack_payment_status,
    )
    register_study_retrieval_routes(app, db, login_required, require_csrf)
    register_request_observability(app, db, require_admin, RequestObservabilityEvent)

def register_gamification_routes(app: Any, **dependencies: Any) -> None:
    """Register XP, streak, study-time and achievement routes."""
    from gamification_routes import register_gamification_routes as register

    register(app, **dependencies)

def register_notification_preference_routes(
    app: Any,
    db: Any,
    PushSubscription: Any,
    require_csrf: Any,
    get_or_create_notification_prefs: Any,
) -> None:
    """Register notification preference and push-subscription routes."""
    from notification_routes import register_notification_preference_routes as register

    register(app, db, PushSubscription, require_csrf, get_or_create_notification_prefs)

def register_social_follow_routes(app: Any, db: Any, **dependencies: Any) -> None:
    """Register social follow and public-profile routes."""
    from social_follow_routes import register_social_follow_routes as register

    register(app, db, **dependencies)

def register_group_routes(app: Any, db: Any, **dependencies: Any) -> None:
    """Register study-group feature routes."""
    from group_routes import register_group_routes as register

    register(app, db, **dependencies)

def register_library_routes(app: Any, db: Any, **dependencies: Any) -> None:
    """Register student Library and content-moderation routes."""
    from library_routes import register_library_routes as register

    register(app, db, **dependencies)


def register_ambassador_routes(app: Any, db: Any, **dependencies: Any) -> None:
    """Register student-facing ambassador and referral endpoints."""
    from ambassador_routes import register_ambassador_routes as register

    register(app, db, **dependencies)


def register_document_reader_routes(
    app: Any,
    db: Any,
    *,
    DocumentReadingProgress: Any,
    require_csrf: Any,
    get_studyable_document: Any,
    document_reader_watermark: Any,
    fetch_private_file_bytes: Any,
    render_watermarked_page: Any,
) -> None:
    """Register native document-reader progress and private page routes."""
    from document_reader_routes import register_document_reader_routes as register

    register(
        app,
        db,
        DocumentReadingProgress=DocumentReadingProgress,
        require_csrf=require_csrf,
        get_studyable_document=get_studyable_document,
        document_reader_watermark=document_reader_watermark,
        fetch_private_file_bytes=fetch_private_file_bytes,
        render_watermarked_page=render_watermarked_page,
    )



def register_student_subscription_routes(app: Any, db: Any, **dependencies: Any) -> None:
    """Register student-facing subscription plans, status and checkout routes."""
    from student_subscription_routes import register_student_subscription_routes as register

    register(app, db, **dependencies)

def register_student_payment_history_route(app: Any, Payment: Any) -> None:
    """Register the student payment-history endpoint."""
    from student_payment_history_routes import register_student_payment_history_route as register

    register(app, Payment)


def register_admin_audit_routes(app: Any, db: Any, AuditLog: Any, User: Any, require_admin: Any) -> None:
    """Register the append-only administrative audit-log reader."""
    from admin_audit_routes import register_admin_audit_routes as register

    register(app, db, AuditLog, User, require_admin)



def register_paystack_callback_route(app: Any, sync_paystack_payment_status: Any) -> None:
    """Register the user-facing Paystack browser-return route."""
    from paystack_callback_routes import register_paystack_callback_route as register

    register(app, sync_paystack_payment_status)


def register_generated_material_route(
    app: Any,
    db: Any,
    *,
    Document: Any,
    GeneratedMaterial: Any,
    login_required: Any,
    can_study_document: Any,
) -> None:
    """Register the exact-artifact replay endpoint with explicit access dependencies."""
    from generated_material_routes import register_generated_material_route as register

    register(
        app,
        db,
        Document=Document,
        GeneratedMaterial=GeneratedMaterial,
        login_required=login_required,
        can_study_document=can_study_document,
    )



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
    """Register the pending 1:1 message-request lifecycle only.

    Message sending, chat creation, E2EE, attachments and realtime remain in
    their existing owners; this module only owns listing, accepting and
    declining pending requests.
    """
    from message_request_routes import register_message_request_routes as register

    register(
        app,
        db=db,
        Conversation=Conversation,
        ConversationParticipant=ConversationParticipant,
        User=User,
        Message=Message,
        require_csrf=require_csrf,
        display_name=display_name,
        active_participant=active_participant,
        datetime=datetime,
    )
