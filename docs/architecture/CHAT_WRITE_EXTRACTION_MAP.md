# Base-chat write boundary map

**Inspected:** 2026-12-17  
**Branch:** `refactor/architecture-boundaries-2026-11`  
**Current PR:** [#79](https://github.com/apexstudying-cmd/prepza/pull/79)  
**Purpose:** characterize the remaining base-chat write surface before any extraction. This is a dependency map, not an authorization to move handlers as one block.

## Existing boundaries

- `chat_models.py` owns the existing `Conversation`, `ConversationParticipant`, `Message`, and `MessageAttachment` ORM models. Keep the compatibility imports in `app.py`; preserve table/column names, constraints, defaults, foreign keys and E2EE fields.
- `chat_read_routes.py` owns only GET `/chats/<conversation_id>` and GET `/chats/<conversation_id>/messages`. It receives explicit `Message`, page-size, membership lookup and serializer dependencies.
- `register_chat_feature_routes` registers the existing group/E2EE feature routes after the base models/helpers exist. Do not duplicate those routes or move their cryptographic/key-envelope behavior into a base-chat module.
- The app-level serializers and membership helpers remain in `app.py`: `_active_participant`, `_get_chat_or_404`, `_serialize_conversation_detail`, `_serialize_chat_message`, and `_serialize_chat_summary`. They are shared by routes and feature registrars.

## Remaining base-chat route inventory

| Route | Existing behavior and coupled dependencies | Extraction caution |
|---|---|---|
| GET `/students` | Explore directory; session user, `Follow`, `FollowRequest`, `User`, `Program`, `db`, `_display_name`. | Adjacent to Explore/social, not a chat write route. Preserve public-profile/suspension filters and current 50-row ordering/limit. |
| GET `/users/search` | Public chat-recipient search; session, `User`, `_display_name`. | Preserve two-character minimum, public/non-suspended filter, ordering and 20-row limit. |
| GET `/message-requests` | Lists pending direct requests addressed to the viewer; `Conversation`, `ConversationParticipant`, `Message`, `User`, `db`, `_display_name`. | Keep requester visibility and suspended-requester filtering aligned with accept/decline semantics. |
| POST `/chats/<id>/accept-request` | Accepts only a pending non-group request not created by the viewer, where viewer is an active participant; mutates status and updated timestamp, commits. | Preserve CSRF, 401/404 behavior and exact pending-to-accepted transition. |
| POST `/chats/<id>/decline-request` | Same recipient-side eligibility; deletes participant rows, messages and conversation in one DB transaction. | Preserve delete order, cascade assumptions, commit boundary and response. Do not conflate with leaving a group. |
| GET `/chats` | Lists accepted conversations for active memberships; uses `ConversationParticipant`, `Conversation`, `_serialize_chat_summary`. | Keep accepted-only filter and current update/id descending order. |
| POST `/chats` | Creates/reuses direct or group chat; session, `User`, `Follow`, `Conversation`, `ConversationParticipant`, `_active_participant`, `db`. Enforces participant limits, suspension checks, follower-only message requests and direct-chat reuse. | High-coupling lifecycle boundary. Preserve sorted/deduplicated participant IDs, 100-member limit, pending-request directionality, reuse response and legacy E2EE defaults. |
| POST `/chats/<id>/messages` | Writes opaque plaintext/ciphertext plus optional attachment; membership helper, `Message`, `MessageAttachment`, idempotency schema/table, PostgreSQL `ON CONFLICT` SQL, serializers, realtime dispatch. | Highest-risk write route. Preserve CSRF, ciphertext/nonce rules, group key epoch, attachment ownership/state, retry reconciliation, commit-before-dispatch and 200 replay/201 create statuses. |
| POST `/chats/<id>/study-documents` | Shares an existing ready, owned Study Hub source through a ready `MessageAttachment` and message; uses `Document`, `DocumentContent`, chat models, serializers and realtime dispatch. | This is source-document sharing, not generated-artifact sharing, Library publishing or a new storage upload. Preserve ownership/removal/readiness checks and no-copy reference semantics. |
| POST `/chats/<id>/attachments/<attachment_id>/study-hub` | Imports a ready shared source into recipient's Study Hub; `MessageAttachment`, `DocumentContent`, `Document`, `db`. | Preserve 410 when source content is unavailable and idempotent existing-document response. |
| POST `/chats/<id>/read` | Updates active participant's `last_read_at`; `ConversationParticipant`, `db`. | Current handler checks active membership directly; do not silently replace with a different conversation guard. |
| PATCH `/chats/<id>` | Renames groups only for group admin/creator; `Conversation`, `ConversationParticipant`, `_get_chat_or_404`, `db`. | Preserve role/creator rule, 100-character validation and updated timestamp. |
| POST `/chats/<id>/leave` | Soft-leaves groups; `Conversation`, `ConversationParticipant`, `_get_chat_or_404`, `db`. | Preserve direct-chat rejection and last-active-admin protection. |
| PATCH `/chats/<id>/messages/<message_id>` | Sender-only edit; `Message`, `_get_chat_or_404`, serializer, realtime update dispatch. | Preserve E2EE nonce/key-epoch update and no-edit-after-delete behavior. |
| DELETE `/chats/<id>/messages/<message_id>` | Sender-only soft delete; clears body/nonce and dispatches update after commit. | Preserve soft-delete semantics and event ordering; never hard-delete messages here. |
| GET `/chats/<id>/messages/search` | Membership-scoped search; disables search for group E2EE; `Message`, `_get_chat_or_404`, serializer. | Preserve group search disable response, deleted-message filter and 50-row limit. |
| POST `/chats/<id>/attachments` | Creates an uploading attachment and signed upload URL; `MessageAttachment`, `_get_chat_or_404`, `create_signed_upload_url`, `secrets`, `re`. | Preserve 20 MiB cap, extension sanitization, private path shape, bucket and 503 behavior. |
| POST `/chats/<id>/attachments/<attachment_id>/uploaded` | Confirms object existence then marks owned, unlinked upload ready; `MessageAttachment`, `storage_object_exists`, `db`. | Preserve owner/conversation checks, one-time uploading state, failed-state commit when object is missing and 409 on reuse. |

## Shared runtime dependencies

- Flask app/request/session/JSON response primitives and the existing `require_csrf` decorator.
- SQLAlchemy `db` session and the existing chat, user, social-follow and document models.
- Existing membership and serialization helpers listed above; avoid creating subtly different copies.
- `CHAT_MESSAGE_CIPHERTEXT_MAX`, `CHAT_ATTACHMENT_MAX_BYTES`, `CHAT_PAGE_SIZE`.
- `chat_realtime_dispatch.dispatch_message` and `dispatch_message_update`. Message events are emitted after the database commit; keep that ordering.
- `_ensure_chat_idempotency_schema` and the `chat_message_idempotency` table for retry-safe sends. The route uses PostgreSQL-specific `ON CONFLICT` SQL; do not replace it with an in-memory or non-atomic check.
- Signed object-storage upload and existence helpers for the two-phase attachment lifecycle.
- `DocumentContent` reference semantics for Study Hub source sharing/import. Do not copy bytes or route generated AI artifacts through this source-document path.

## Recommended extraction sequence

1. **Characterize before moving:** add real Flask/database route tests for message-request directionality, direct-chat reuse, and create-chat follower restrictions. Current module-contract tests do not replace these runtime contracts.
2. **Extract request lifecycle only after those tests:** `GET /message-requests`, accept and decline can form a coherent module, but `POST /chats` must be included only if the same tests prove the pending/reuse state transitions remain intact.
3. **Treat message write as its own high-risk boundary:** first add runtime tests for CSRF, E2EE mode/nonce/key epoch, attachment ownership, idempotency replay/concurrency, commit-before-dispatch and failure recovery. Then inject dispatch and idempotency dependencies explicitly.
4. **Keep attachment upload separate from message send:** test signed URL creation, storage confirmation, ownership, failed upload and one-time confirmation before extracting.
5. **Extract group metadata and Study Hub source sharing independently** only after their own route contracts exist. Keep the existing E2EE/group registrar separate.
6. **Leave Explore directory/search and read-only search routes separate** from mutations unless a tested shared boundary emerges.

## Invariants for any future move

- Preserve endpoint names, methods, paths, registration order, CSRF and authentication behavior, response bodies/statuses, membership rules and error text.
- Preserve database transaction boundaries, idempotency and dispatch order, E2EE ciphertext/nonce/key-epoch semantics, and attachment ownership/storage states.
- Preserve the existing UI, navigation, realtime behavior and API calls. This backend refactor must not require frontend changes.
- Keep `app.py` as the composition root; pass dependencies explicitly and register at the original route positions.
- Do not perform live storage/provider operations, send real messages, change production data, or invent payout/payment semantics during this work.

**Current conclusion:** the base-chat write surface is not one safe extraction. Its independent lifecycles must be characterized separately. No production route was moved in this mapping pass.


## 2026-12-15 — verification update

The pending recipient-decline/CSRF regression is verified through descendant PR-head CI on f657977e7cc8a815aa62bf532aec60949b220845. The exact-head Release Browser run 49287965783 passed; the Backend Shared Extension run 49287965886 also passed. The test from ancestor 306c4aa exercises missing-CSRF rejection, outsider denial, request persistence, recipient decline, conversation deletion/list cleanup and replay rejection. This does not yet prove the base-chat request registrar's dependency-forwarding and registration-order contract. No route was moved in this pass.
 

## 2026-12-17 verification note

The live PR #79 head is `3027161e3ba592127ef8803ac61e836dd7c06c58`; its exact pull_request workflow inventory is 17 PASS and one path-conditioned SKIPPED, with zero failures or in-progress runs. This confirms the existing route-registry/chat and broader regression workflow suite at this head; it does not authorize extraction of the higher-risk send, E2EE, attachment or realtime paths. The message-request boundary remains pending runtime registration/dependency-order coverage before movement.

## 2026-12-18 — exact-head verification update

The release ledger records PR #79 head `3b88e6b80557a7d9d79abde20131adffacf17981` as the latest documentation-only descendant of the previously verified application/test head `3027161e3ba592127ef8803ac61e836dd7c06c58`. GitHub Actions reports 18 completed `pull_request` workflows on `3b88e6b`: 17 PASS, zero FAIL, zero in progress, and StudyHub Library Flow SKIPPED by its path condition. Release Browser, Backend Shared Extension, Frontend Build, PostgreSQL Backup Restore, E2EE Chat/Security, B2B and the remaining triggered contracts passed. The six intervening commits were documentation-only; this is exact-head CI evidence for the unchanged application/test code, not new runtime coverage. No local test command was run in this documentation reconciliation.

The existing recipient-decline/CSRF runtime regression remains covered by the descendant Release Browser disposable-PostgreSQL suite, but there is still no dedicated base-chat request registrar contract proving dependency forwarding and registration order. Do not extract GET `/message-requests`, accept/decline or `POST /chats` until that runtime contract exists and passes. Keep message sending, E2EE, attachment and realtime paths separate. Architecture remains IN_PROGRESS; release remains BLOCKED. No provider transaction, payout, production data change, merge or deployment occurred.


## 2026-12-19 — live registry inspection

2026-12-19: Exact PR #79 head 8cc36e62dbae23ee3494fd3ae47e994fec6fc5bb. GitHub pull_request inventory: 18 completed workflows; 17 success, 1 skipped (StudyHub Library Flow path condition), 0 failures, 0 in progress. Release Browser/Cross-System Regression https://github.com/apexstudying-cmd/prepza/actions/runs/50294641606 PASS; Backend Shared Extension Contract https://github.com/apexstudying-cmd/prepza/actions/runs/50294641592 PASS; Frontend Build (TypeScript, source-transform/module contracts, production Vite build and audits) https://github.com/apexstudying-cmd/prepza/actions/runs/50294641678 PASS; PostgreSQL Backup Restore Rehearsal https://github.com/apexstudying-cmd/prepza/actions/runs/50294641764 PASS (existing-database upgrade/data preservation and PostgreSQL 17 custom-format backup/restore). Admin Route, Academic Catalog, Student/Frontend contracts, E2EE Chat/Security, B2B, AI generation/economics, Study Hub Runtime, Study navigation, Kokoro worker and Prepza control API also succeeded. StudyHub Library Flow https://github.com/apexstudying-cmd/prepza/actions/runs/50294641598 was SKIPPED, not PASS. This is GitHub Actions evidence for this exact PR head; no local tests were run in this documentation reconciliation. PR #79 remains the sole open PR, draft and unmerged, targeting main at 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3.

Live route_registry.py exposes register_chat_read_routes but no base-chat request registrar. The request lifecycle remains inline in app.py; current runtime coverage for recipient decline/CSRF/deletion/replay is not a substitute for a real registrar contract. The next safe step is to introduce a request-only registrar with explicit model/helper dependencies and register it at the existing route position, then test dependency identity, endpoint/method presence and relative registration order. Do not include POST /chats, message writes, E2EE, attachment lifecycle or realtime dispatch.


## 2026-12-20 — request-only routes extracted

The pending 1:1 request lifecycle is no longer inline in app.py. message_request_routes.py owns GET /message-requests and POST accept/decline only. route_registry.py forwards the nine explicit dependencies, and app.py registers the feature at its former position before GET /chats. The handlers preserve recipient-only eligibility, CSRF on mutations, 401/404 responses, accepted status transition, decline deletion order and commit boundary. The route registry contract test verifies exact dependency identity and route methods/paths; disposable-PostgreSQL lifecycle coverage remains in tests/test_local_qa_real_world.py.

The remaining base-chat inventory in this map must now treat those three routes as extracted. Keep POST /chats, POST /messages, study-document sharing/import, read-state, group rename/leave, message edit/delete/search, and attachment create/confirm in their current owners until each receives separate lifecycle characterization. This extraction is NOT_VERIFIED: the 2026-12-20 exact-head workflow records failed before exposing test steps/logs, and no local runtime was available. Do not merge or infer a pass from the prior 8cc36e6 CI snapshot.


## 2026-12-22 — current request-route ownership correction

The earlier route table and extraction sequence above are historical and are superseded for the three pending-request endpoints. Current source has `message_request_routes.py` owning `GET /message-requests`, `POST /chats/<id>/accept-request`, and `POST /chats/<id>/decline-request`. `route_registry.py` exposes `register_message_request_routes` with explicit dependency forwarding; `tests/test_backend_route_registry_contract.py` imports and tests the registrar. `app.py` preserves the prior registration point. The request lifecycle extraction is PRESENT, but exact-head runtime verification remains NOT_TESTED because Actions jobs expose no steps/logs. Chat creation, message writes, E2EE, attachments and realtime remain outside this module.

2026-12-22: Current PR #79 head d7cece8689e21347d2cc64bd263f9484cbd0dd03 is six documentation-only commits beyond 7b05fda056db531141fe6bf971b244952a3d2380; compare confirms only qa/release_status.json and four documentation files changed. PR #79 is the sole open PR, draft/unmerged, targeting main 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3. Exact pull_request inventory on d7cece: 18 workflows, 17 workflow-level failures, one path-conditioned StudyHub Library Flow skip. GitHub accepted rerun requests for all 17 failed workflow runs; rechecks showed retries also completed as failures. Representative latest-attempt jobs (Frontend Build, Backend Shared Extension, Release Browser, and both PostgreSQL restore jobs) returned no steps/log URL; job-log retrieval returned BlobNotFound/404. This is an Actions execution/diagnostic failure, not evidence that 17 application test suites ran and failed. Test-step results and root cause remain NOT_TESTED/UNDIAGNOSED. Do not claim the message-request extraction passes or merge. Source inspection confirms message_request_routes.py owns GET /message-requests and POST accept/decline, with explicit nine-dependency registration in route_registry.py and registry tests importing the registrar. Chat creation, message writes, E2EE, attachments and realtime remain outside. No local checkout/runtime is available, so no local tests were run. Architecture IN_PROGRESS; release BLOCKED. No provider, production-data, payment, paid-infrastructure, merge or deployment action occurred.


## 2026-12-30 — exact-head request-boundary verification refresh

Live PR #79 head: `d7a24b7484128a770dae0d23a09657b1f6eccb36`. The exact pull_request workflow inventory completed 18 runs: 17 PASS, zero FAIL, zero in progress, and StudyHub Library Flow SKIPPED by its path condition. The skip is not a pass. See `qa/release_status.json` for run IDs and links. Current source inspection confirms the request-only registrar still forwards its nine dependencies and the app retains its prior registration position. The CI result verifies the checked workflows at this head; it does not establish live provider, production or host behavior. Keep chat creation, message writes, E2EE, attachments and realtime separate. Architecture remains IN_PROGRESS and release remains BLOCKED.
