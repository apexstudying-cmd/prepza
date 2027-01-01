## 2026-12-31 — exact PR-head release evidence refresh

- [x] Rechecked the latest `main` ref: `7922fa0d27fb275382e9fa4f46bfe4f242acdcf3` (last commit 2026-11-14). The existing architecture integration PR #79 remains the only open PR, draft and unmerged, targeting that main SHA.
- [x] Rechecked PR #79 exact head `ac90d0fd7015d069bd7a53f1582e99a1f174e0f2`: 18 completed `pull_request` workflows, **17 PASS, 1 SKIPPED, 0 FAIL**. StudyHub Library Flow was skipped by its path condition and is not counted as a pass.
- [x] Release Browser/Cross-System Regression run [52746958994](https://github.com/apexstudying-cmd/prepza/actions/runs/52746958994) completed production-image build, disposable PostgreSQL/Redis startup and migrations, responsive browser checks, Shop buyer/seller/admin journeys, B2B browser-to-ledger regression, full disposable PostgreSQL QA, online/offline generated-artifact journeys and screenshot upload.
- [x] Frontend Build [52746958944](https://github.com/apexstudying-cmd/prepza/actions/runs/52746958944), Backend Shared Extension [52746958932](https://github.com/apexstudying-cmd/prepza/actions/runs/52746958932), and PostgreSQL Backup Restore [52746958972](https://github.com/apexstudying-cmd/prepza/actions/runs/52746958972) completed successfully on that same exact head. Backup/restore includes an existing-database upgrade/data-preservation rehearsal and PostgreSQL 17 custom-format backup/restore into a disposable database.
- [x] Refreshed `qa/release_status.json` in documentation commit `c576967a757150067787a92508cfece588b26ad8`. It records the exact-head run inventory and keeps the overall release status BLOCKED.
- [ ] The new documentation commit has not yet received its own exact-head workflow inventory. Do not attribute the preceding 17/1 result to later commits until rechecked.
- [ ] Provider staging, production host environment, external monitoring delivery, human Shop/Home/PWA sign-off, performance acceptance and deployment remain NOT_TESTED or otherwise open as recorded in the release ledger. No live provider, production, payment, deployment or paid infrastructure operation was performed.

This is GitHub Actions/disposable-environment evidence only. It is not production certification or a claim that all release gates are cleared.

## 2026-12-29 — first student-beta scope freeze

- [x] Ambassador program and payouts postponed until after launch; reversible code pause is implemented and CI-verified.
- [x] B2B advertising monetization/viewability claims are post-launch; preserve code, but do not make CPA or tamper-proof viewability claims for the first student beta.
- [x] AI generation/retrieval/citation features remain disabled for the first beta under the existing AI kill switch; preserve code and saved-artifact replay, but do not require RAG backfill or human citation review while AI is not offered.
- [ ] Keep core student journeys, chat/E2EE, uploads, Library, Study Hub and Shop in the launch acceptance scope. Shop live payment/provider checks and human UX sign-off remain open.
- [ ] Keep provider verification, external monitoring, Home/PWA sign-off, performance and hosting/deployment readiness as active release work.

Only the first three items above are intentionally post-launch; this does not make the overall release ready. See the release ledger for the remaining active gates.

## 2026-12-29 — reversible ambassador-program launch pause

- [x] Require explicit opt-in via `PREPZA_AMBASSADOR_ENABLED=true`; unset/missing defaults to disabled, and the existing `ambassador_program_enabled` SystemSetting must also remain true before the feature can run.
- [x] Block new student applications and payout requests while disabled.
- [x] Stop new referral attribution at signup and rely on the existing disabled-program guard to suppress new commissions.
- [x] Block admin approve/reject/suspend/reinstate and payout approve/reject/sync mutations while disabled. Read-only historical admin views remain available.
- [x] Remove the Ambassador Program entry from the student Profile menu while preserving the screen/module and existing records for later reactivation.
- [ ] Before deployment, verify the active host does not set `PREPZA_AMBASSADOR_ENABLED=true`. No hosting environment was changed by this repository update.
- [ ] Reopen only after launch, with approved transfer-state rules, implemented Paystack transfer helpers, dedicated tests and safe provider verification. Re-enable both the environment flag and SystemSetting deliberately; do not merely flip the flag while transfer implementation is incomplete.

The pause preserves existing ambassador/referral/payout rows and does not alter Paystack webhook confirmation for any transfer already initiated. It does not implement, approve or initiate a payout. The pause is reversible; the ambassador code is retained.

Verification on application/test head `a0e020c28248d4b7d3c77da1238e6e9fc3b88367`: exact pull_request inventory completed with 18 workflows — 17 PASS, one path-conditioned StudyHub Library Flow SKIPPED, zero failures. Backend Shared Extension Contract passed (121 tests, 13 warnings); Release Browser/Cross-System Regression passed production image build, disposable PostgreSQL/Redis, Alembic and SQL-ledger migrations, phone/tablet browser checks, Shop buyer/seller/admin journeys, B2B browser-to-ledger regression, full disposable PostgreSQL QA (115 passed, 0 failed) and online/offline generated-artifact journeys. Frontend Build, Student Frontend Contract, Admin Route Contract, E2EE, backup/restore and remaining triggered workflows passed. These are CI/disposable-environment results only; no live provider, production environment or deployment was verified.

## 2026-12-29 — launch scope decision: ambassador program postponed

The product owner has decided to postpone the ambassador program until after the initial student launch. Ambassador recruitment, approval/management as a launch feature, Paystack transfer initiation/synchronization, payout state transitions, retries, reversals and transfer webhooks are out of launch scope. Do not implement missing transfer helpers, invent money-state rules, expose ambassador payouts as a launch promise, or initiate transfers. Preserve existing code and data without expanding the feature; review whether any ambassador entry points need to be hidden/disabled for the launch only after inspecting their current UI and route wiring. Reopen this work only when the program is explicitly restarted after launch.

The release ledger marks `ambassador_transfer_integrity` as `DEFERRED`, not PASS. This decision removes ambassador transfers as a launch blocker; it does not verify them. The current application/test head `4b9dc1643db61aaf4850c8cf874fb936ff88bedd` has 17 successful pull-request workflows, one path-conditioned skip and zero failures. The CI result does not verify external providers, hosting or production behavior.

## Immediate cost-control switch (2026-12-19)

- [x] Add reversible `PREPZA_AI_ENABLED` server-side kill switch at the central AI router and direct OpenAI adapter boundary.
- [x] Stop new podcast audio job creation and Kokoro worker claims while disabled; preserve ready saved artifacts and replay paths.
- [x] Document how to disable/re-enable without deleting AI code or saved materials in `docs/operations/AI_FEATURE_SWITCH.md`.
- [ ] Verify the active hosting environment has `PREPZA_AI_ENABLED` unset or set to `false`; the code now defaults to disabled. This is an operator verification; the repository change does not alter Render/Oracle environment variables.
- [ ] Confirm exact-head CI for the switch. Do not claim provider staging or production verification from CI.

## 2026-12-19 — exact PR-head verification and route-boundary inspection

2026-12-19: Exact PR #79 head 8cc36e62dbae23ee3494fd3ae47e994fec6fc5bb. GitHub pull_request inventory: 18 completed workflows; 17 success, 1 skipped (StudyHub Library Flow path condition), 0 failures, 0 in progress. Release Browser/Cross-System Regression https://github.com/apexstudying-cmd/prepza/actions/runs/50294641606 PASS; Backend Shared Extension Contract https://github.com/apexstudying-cmd/prepza/actions/runs/50294641592 PASS; Frontend Build (TypeScript, source-transform/module contracts, production Vite build and audits) https://github.com/apexstudying-cmd/prepza/actions/runs/50294641678 PASS; PostgreSQL Backup Restore Rehearsal https://github.com/apexstudying-cmd/prepza/actions/runs/50294641764 PASS (existing-database upgrade/data preservation and PostgreSQL 17 custom-format backup/restore). Admin Route, Academic Catalog, Student/Frontend contracts, E2EE Chat/Security, B2B, AI generation/economics, Study Hub Runtime, Study navigation, Kokoro worker and Prepza control API also succeeded. StudyHub Library Flow https://github.com/apexstudying-cmd/prepza/actions/runs/50294641598 was SKIPPED, not PASS. This is GitHub Actions evidence for this exact PR head; no local tests were run in this documentation reconciliation. PR #79 remains the sole open PR, draft and unmerged, targeting main at 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3.

The live source inspection confirms route_registry.py has register_chat_read_routes but no base-chat message-request registrar. Existing tests/test_backend_route_registry_contract.py verifies read-route forwarding and other feature registrars; it does not yet prove forwarding/order for GET /message-requests, accept and decline. Existing disposable-PostgreSQL tests characterize recipient-only decline, CSRF rejection, unauthorized participants, deletion and replay. Do not add a fake registrar just to satisfy a test: first define a narrow registrar for the request-list/accept/decline handlers with explicit dependencies and preserve its original registration point in app.py, then test dependency identity and URL-map registration/order against the real Flask app. Keep POST /chats, message sending, E2EE, attachments and realtime separate until their own lifecycle contracts pass.

No application code was changed in this run. Architecture remains IN_PROGRESS; release remains BLOCKED by missing ambassador-transfer implementations/state semantics, provider staging, retrieval/index invalidation and citation review, external monitoring/request-ID propagation, independent B2B viewability, human Shop/Home/PWA sign-off, performance and deployment readiness.

## 2026-12-18 — exact-head evidence and next engineering boundary

The release ledger records PR #79 head `3b88e6b80557a7d9d79abde20131adffacf17981`: GitHub reports 18 completed pull-request workflows, 17 PASS, zero FAIL, zero in progress, and one path-conditioned StudyHub Library Flow SKIPPED. The six commits after application/test head `3027161e3ba592127ef8803ac61e836dd7c06c58` are documentation-only, so these checks verify the unchanged application/test code plus its documentation descendant; no new application runtime coverage or local test run is claimed. The latest evidence and run links are in `qa/release_status.json`.

Next bounded code task: add an executable route-registry contract for the base-chat request lifecycle before extracting any handlers. It must prove explicit dependency forwarding and original registration order for GET `/message-requests`, POST accept/decline, and preserve the current `POST /chats` lifecycle boundary. Existing runtime tests cover decline authorization/CSRF/deletion/replay, but do not prove a registrar contract because no request registrar exists yet. Keep message sending, E2EE, attachments and realtime separate. Do not infer missing Paystack ambassador-transfer semantics. Architecture remains IN_PROGRESS and release remains BLOCKED.

## 2026-12-15 — exact live PR-head verification and QA reconciliation

2026-12-15: Verified live PR #79 head 7af25148e61cc560c9ba0ac0b3a03485b850cfcb. GitHub reports 18 completed pull_request workflow runs on this exact SHA: 17 success, 1 skipped (StudyHub Library Flow path condition), 0 failures, 0 in-progress. Exact-head runs: Release Browser 49476654696; Frontend Build 49476654645; Backend Shared Extension 49476654744; PostgreSQL Backup Restore 49476654555; E2EE Chat 49476654782; E2EE Security 49476654619; B2B Contract 49476654801; AI Generation 49476654613; Student Contract 49476654623; Admin Route 49476654864; Academic Catalog Route 49476654597; Study Hub Runtime 49476654614; Student Frontend Contract 49476654671; Study Navigation 49476654683; AI Economics 49476654553; Kokoro GPU worker 49476654587; Prepza Control API 49476654581. StudyHub Library Flow run 49476654602 is SKIPPED, not PASS. The recipient decline/CSRF regression is included in the descendant Release Browser disposable-PostgreSQL suite per existing test lineage; no local test command was run in this documentation reconciliation.

The repository main branch remains `7922fa0d27fb275382e9fa4f46bfe4f242acdcf3`. PR #79 is the only open PR; it remains draft, unmerged and targets main. Its live head is [7af2514](https://github.com/apexstudying-cmd/prepza/commit/7af25148e61cc560c9ba0ac0b3a03485b850cfcb). This supersedes the earlier f657977 snapshot. No application code or runtime behavior changed; no local tests were run during this documentation reconciliation.

The next code task remains characterization of base-chat request route registration order and dependency forwarding before extraction. Keep message sending, E2EE, attachments and realtime outside that extraction. Architecture remains IN_PROGRESS. Release remains BLOCKED by unresolved Paystack ambassador-transfer helper/state semantics, unverified provider staging, independent B2B viewability, page-text/index invalidation and human citation review, external monitoring delivery/request-ID propagation, human Shop/Home/PWA sign-off, performance and deployment readiness. No production or provider actions were performed.

## 2026-12-15 — exact PR-head CI and architecture-map reconciliation

Exact PR #79 pull_request inventory on f657977e7cc8a815aa62bf532aec60949b220845: 18 completed workflow runs; 17 PASS, one path-conditioned StudyHub Library Flow SKIPPED, zero FAIL and zero in-progress. Release Browser 49287965783, Frontend Build 49287965833, Backend Shared Extension 49287965886, PostgreSQL Backup Restore 49287965941, E2EE Chat 49287965908 and E2EE Security 49287965954 all succeeded. The recipient decline/CSRF regression from ancestor 306c4aa is included in this descendant Release Browser PostgreSQL suite. No separate local test command was run.

The current PR #79 head is [f657977](https://github.com/apexstudying-cmd/prepza/commit/f657977e7cc8a815aa62bf532aec60949b220845); PR #79 remains the only open PR, draft and unmerged, targeting `main` at `7922fa0d27fb275382e9fa4f46bfe4f242acdcf3`. The release ledger and QA records previously stopped at 049aca2. This entry reconciles them to the current head. No application code, UI, navigation, database schema, payment behavior, production data or provider operation changed in this documentation pass.

The chat request decline/CSRF test is now covered by successful descendant CI, but extraction is still gated on explicit route-registry forwarding/registration-order runtime contracts and any remaining request-state edge cases. The existing `route_registry.py` exposes no base-chat request registrar yet; keep `app.py` as composition root and preserve the current registration position when a tested extraction is eventually made. Do not move message sending, E2EE, attachment or realtime logic with it.

Architecture remains IN_PROGRESS. Release remains BLOCKED by provider staging, missing Paystack ambassador transfer implementations/money-state semantics, page-text/index invalidation and human citation review, external monitoring delivery/request-ID propagation, independent B2B viewability, human Shop/Home/PWA sign-off, performance and deployment readiness. No local test command was run during this evidence reconciliation.

## 2026-11-30 — exact-head verification and tracker reconciliation

PR #79 remains the single open integration PR on `refactor/architecture-boundaries-2026-11`, exact head `a60d8f305c24fb6337f130560176a31b0501f411`, targeting `main` at `7922fa0d27fb275382e9fa4f46bfe4f242acdcf3`. The exact-head Actions inventory contains 18 associated workflow runs: 17 succeeded and StudyHub Library Flow was skipped by its path condition (not counted as a pass). Release Browser/Cross-System Regression [46439946938](https://github.com/apexstudying-cmd/prepza/actions/runs/46439946938), Frontend Build [46439947434](https://github.com/apexstudying-cmd/prepza/actions/runs/46439947434), Backend Shared Extension Contract [46439947056](https://github.com/apexstudying-cmd/prepza/actions/runs/46439947056), PostgreSQL Backup Restore [46439947409](https://github.com/apexstudying-cmd/prepza/actions/runs/46439947409), E2EE Security [46439946990](https://github.com/apexstudying-cmd/prepza/actions/runs/46439946990), E2EE Chat [46439946915](https://github.com/apexstudying-cmd/prepza/actions/runs/46439946915), B2B Contract [46439946953](https://github.com/apexstudying-cmd/prepza/actions/runs/46439946953), Student/Admin/Academic contracts and the other triggered workflows succeeded on that SHA. The frontend build includes TypeScript and production Vite build; the release browser job completed responsive, offline and cross-system checks. The backup job passed disposable existing-database preservation and PostgreSQL 17 custom-format restore. These results verify this PR head only; they do not prove live Paystack/SES/OpenAI/R2/audio provider behavior or production deployment.

The previous release ledger and architecture tracker had stopped at 2026-11-27/25-Nov evidence despite newer commits. `qa/release_status.json` now records the exact 30-Nov head and superseding exact-head CI, browser, migration and restore evidence. Overall release remains BLOCKED. Shop live provider verification, B2B independent viewability integrity, citation/page-text validation, external provider checks and production deployment/monitoring remain unresolved. Architecture extraction remains IN_PROGRESS pending explicit final inventory/closure; green CI alone is not a claim that every backend boundary is complete.

## 2026-11-25 — exact-head release regression completed

PR #79 head `25ed940ce10794e3a08a7bc0a83600fce04802dc` now has a completed exact-head GitHub Actions inventory: 18 workflow runs, 17 `success` and one path-conditioned `SKIPPED` (`StudyHub Library Flow`, [45339168749](https://github.com/apexstudying-cmd/prepza/actions/runs/45339168749)). The previously pending Release Browser/Cross-System Regression [45339168790](https://github.com/apexstudying-cmd/prepza/actions/runs/45339168790) completed successfully. Frontend Build [45339168848](https://github.com/apexstudying-cmd/prepza/actions/runs/45339168848), Backend Shared Extension [45339168679](https://github.com/apexstudying-cmd/prepza/actions/runs/45339168679), E2EE Chat [45339168492](https://github.com/apexstudying-cmd/prepza/actions/runs/45339168492), E2EE Security [45339168602](https://github.com/apexstudying-cmd/prepza/actions/runs/45339168602), and PostgreSQL Backup Restore [45339168546](https://github.com/apexstudying-cmd/prepza/actions/runs/45339168546) also succeeded. The exact-head browser/cross-system gate is now PASS; earlier `9afc1eee` IN_PROGRESS records are superseded.

Main is one commit ahead by ancestry, but its only changed file (`tests/test_library_screen_module_contract.py`) has the same blob SHA on main and PR #79, so the correction is already present in PR content. No production source, UI, business rule, provider or deployment operation changed in this evidence reconciliation. Architecture remains IN_PROGRESS and release remains BLOCKED by the outstanding gates.

# Prepza — Persistent Engineering Execution Tracker

Last updated: 2026-11-23
Branch: refactor/architecture-boundaries-2026-11; consolidated PR #79 remains open/draft against main 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3. Latest application-code/test head: 9afc1eee078042c765d3ea48eb25ec78173830df. The two existing base-chat GET handlers now live in chat_read_routes.py and are registered after create_chat at their original position. Explicit dependencies preserve session authentication, membership-scoped 404 behavior, existing serializers, before_id filtering, descending DB order, 50-message pagination and chronological response order. Four focused Flask contracts pass within Backend Shared Extension (110 passed, 13 warnings); Frontend Build passed 192 source/module + 5 offline Library tests, TypeScript, production Vite build and audits; E2EE Chat, E2EE Security and PostgreSQL Backup Restore also passed. Sixteen triggered workflows succeeded, one path-conditioned StudyHub Library Flow was SKIPPED, and exact-head Release Browser 45338511095 was still IN_PROGRESS at documentation time. Do not claim full exact-head browser regression until it finishes. Current source sizes: frontend/src/App.tsx 2,066 lines; app.py 5,704 lines, with 45 @app.route and 22 method-specific Flask decorators (67 total). No UI, navigation, styling, database schema, message-write, realtime, E2EE, payment or product behavior changed. Architecture remains in progress and release remains BLOCKED.

Status:
- [x] completed/verified
- [~] in progress/partially verified
- [ ] not yet completed

Rule: require evidence before marking production work complete.

## Repository architecture refactor (2026-10-31)

See [Repository Architecture and Safe Refactor Plan](architecture/REPOSITORY_REFACTOR_PLAN.md) for the verified module map, target structure, safety rules, and staged sequence.

- [x] Create the architecture foundation and extract shared frontend API/theme/icon/type modules, onboarding, Ambassador, Settings, shared Pill UI, and push-notification helpers (PR #56 merged as `8cc73fbf5c511fe1c5c0abdc69bcae7dc7afe779`).
- [x] Extract Podcast Library and shared podcast metadata on [PR #59](https://github.com/apexstudying-cmd/prepza/pull/59), merged as `6a780eaf58976e2ff851615ec266c8aed75e2071`.
- [x] Extract Achievements screen and response types on `main` (commit `fced492950e6f038f4b070e3e0dd452dd474ce0d`).
- [x] Extract My Study from the current `main` source into `frontend/src/screens/study/StudyMaterialsScreen.tsx` in the single integration [PR #61](https://github.com/apexstudying-cmd/prepza/pull/61); preserve document/material API calls, IndexedDB account scoping, online/offline merge behavior, saved Library entries, replay/navigation, and last-study resume via an explicit callback.
- [x] Make the active Library/My Study and last-study-resume prebuild transforms module-aware; prevent the legacy student-navigation transform from reintroducing an inline My Study screen.
- [x] Add source contracts for module ownership, online/offline/replay behavior, transformer routing, idempotency, and last-study callback wiring.
- [x] Verify TypeScript and production Vite build, source-transform/module contracts, student/admin/B2B, AI generation/economics, and E2EE workflows on the tested PR #61 head.
- [x] Verify disposable PostgreSQL/Alembic/SQL-ledger path, mobile/tablet browser checks, B2B browser-to-ledger regression, full 98-case disposable PostgreSQL QA suite, and online/offline Study Hub plus generated-artifact browser journeys.
- [x] Upload responsive screenshots from the tested release-browser workflow.
- [x] Merge the consolidated integration PR #61 after final-head checks passed; squash merge is `11e626f943f05e48161e8a8b4487715ac9257f53`.
- [x] Extract the existing `/keys/backup` POST/GET handlers into `e2ee_key_backup_routes.py`, registered through `route_registry.py` at the original position with explicit `db`, `UserKey` and `require_csrf` dependencies. Preserve endpoint names, methods, session ownership, CSRF behavior, validation, error JSON, persistence and response shapes; exact-head Flask/SQLite and registry contracts pass.
- [~] Continue backend decomposition using the established app-factory, shared-extension, auth-guard, model-domain and route-registry boundaries. Document-reader, gamification, group, Library, notification, social-follow, ambassador, student-subscription, payment-history, administrative-audit, Paystack callback and E2EE key-backup route modules are present. Map the remaining document/generation and base-chat dependencies before each bounded extraction; preserve endpoint/method/decorator/response/authorization contracts.
- [x] Extract the existing Group Detail screen into `frontend/src/screens/groups/GroupDetailScreen.tsx` and group response types into `frontend/src/types/groups.ts` in [PR #62](https://github.com/apexstudying-cmd/prepza/pull/62), squash-merged to `main` as `adbd7a9fc5bac3487e67f6f3ea319a3845e7401b`, preserving the original 417-line screen body byte-for-byte; only module imports/props and type exports changed. Frontend Build run [41233691287](https://github.com/apexstudying-cmd/prepza/actions/runs/41233691287) and Release Browser/Cross-System Regression run [41233691818](https://github.com/apexstudying-cmd/prepza/actions/runs/41233691818) passed on the PR code head `a342e822ca3a240257ecb5f8f84ad27d873985ac`; post-merge Frontend Build and Release Browser/Cross-System Regression run [41234848528](https://github.com/apexstudying-cmd/prepza/actions/runs/41234848528) also passed on exact merge commit `adbd7a9fc5bac3487e67f6f3ea319a3845e7401b`.
- [x] Extract the existing follower/following and follow-request screens into `frontend/src/screens/social/FollowScreens.tsx` with shared contracts in `frontend/src/types/social.ts` in PR #64, merged as `7b0e9301543beabc5dee02af2388983737bada5c`; original screen bodies are preserved and post-merge Frontend Build and Release Browser/Cross-System Regression passed on the exact merge commit.
- [x] Extract the persisted `EduUploadForm` compatibility route into `frontend/src/screens/upload/EduUploadFormScreen.tsx` in the single consolidated PR #79. Its existing component body is byte-identical after ignoring only trailing blank lines; local content-type state, six choices, fields, layout, styling, TopBar back action and Upload destination are unchanged. Keep `edu-upload-form` in the Screen union, route dispatch, BottomNav Home grouping and sessionStorage-restored navigation stack. Frontend Build [44031976544](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976544) and full Release Browser [44031976661](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976661) passed on exact code head `4a5cfc10b4e20e308436f5f64f9bbf235be0f243`.
- [x] Extract `/subscription/plans`, `/subscription/status` and `/subscription/upgrade` into `student_subscription_routes.py`, registered through `route_registry.py` at the original location. Preserve plan payload fields, manual session authentication, 1-per-20-second limiter, CSRF guard, pending-checkout recovery, Paystack initialization arguments, payment/order persistence and response shapes. Backend Shared Extension Contract, Frontend Build and PostgreSQL Backup Restore pass on exact code head `f42d447ddde2c5c72100884f83c2358c6e163535`; Release Browser remains IN_PROGRESS. `/payment-history` and Paystack callback/webhook remain inline for a separately characterized boundary.
- [ ] Replace source-mutating prebuild scripts with committed source changes incrementally; do not remove the build chain until every transform has a tested source equivalent.

**PR-head evidence:** [Release Browser and Cross-System Regression run 41231975496](https://github.com/apexstudying-cmd/prepza/actions/runs/41231276667) passed on tested application-code commit `48cae15227e7af3fe30c6b3fc62e2a7995a59cc7` before the documentation-only PR head `423cabde07954fc7f5fa8224087cd8b6b3f0bfa6` was merged as `11e626f943f05e48161e8a8b4487715ac9257f53`: production image build; disposable PostgreSQL/Redis; 43 migration files and controlled SQL ledger verified; 98 passed, 0 failed, 3,536 warnings; mobile/tablet responsive browser smoke; B2B browser-to-ledger checks; My Study local-PDF/offline lifecycle; all 12 generated-material replays; cached podcast audio; zero generation POSTs during offline replay; responsive screenshots uploaded. [Frontend Build run 41231276655](https://github.com/apexstudying-cmd/prepza/actions/runs/41231276655), [Student Frontend Contract run 41231276740](https://github.com/apexstudying-cmd/prepza/actions/runs/41231276740), [Study navigation run 41231276654](https://github.com/apexstudying-cmd/prepza/actions/runs/41231276654), [Student contract run 41231276634](https://github.com/apexstudying-cmd/prepza/actions/runs/41231276634), [Admin Route Contract run 41231276609](https://github.com/apexstudying-cmd/prepza/actions/runs/41231276609), [B2B validation run 41231276595](https://github.com/apexstudying-cmd/prepza/actions/runs/41231276595), [AI generation run 41231276739](https://github.com/apexstudying-cmd/prepza/actions/runs/41231276739), [AI economics run 41231276651](https://github.com/apexstudying-cmd/prepza/actions/runs/41231276651), [E2EE Security run 41231276738](https://github.com/apexstudying-cmd/prepza/actions/runs/41231276738), [E2EE Chat run 41231276664](https://github.com/apexstudying-cmd/prepza/actions/runs/41231276664), and [Prepza control API run 41231276606](https://github.com/apexstudying-cmd/prepza/actions/runs/41231276606) also passed. The separate StudyHub Library Flow workflow was skipped; Study Hub offline and artifact behavior was exercised by the release-browser workflow. This CI evidence does not certify live Paystack, SES, OpenAI, R2, or GPU provider behavior, and it does not clear unrelated product release gates.

**Post-merge verification:** the squash-merge commit `11e626f943f05e48161e8a8b4487715ac9257f53` is on `main`. On that exact commit, Frontend Build, Admin Route Contract, Chat UX Contract, E2EE Security, Student Frontend Contract, AI Economics, Screen Loading Audit, Realtime Runtime Regression, E2EE Chat, Kokoro GPU worker validation, Student contract validation, and Release Browser/Cross-System Regression run [41232497342](https://github.com/apexstudying-cmd/prepza/actions/runs/41232497342) passed. The latter completed production-image, disposable-database, migration-ledger, responsive browser, B2B, and online/offline artifact journeys.

## Local Supabase data migration and database learning (2026-10-31)

- [x] Create the durable engineering walkthrough: [Local Supabase Data Migration Walkthrough](engineering/LOCAL_SUPABASE_DATA_MIGRATION_WALKTHROUGH.md). It records the verified local backup, Supabase custom-format export, archive check, schema inventory, Alembic revision investigation, Docker/frontend/backend/hosting concepts, commands, mistakes, and current safety boundaries.
- [x] Verify source archive integrity and initial public table-name inventory (local: 112; Supabase: 107; five local-only table names; no Supabase-only names found in that inventory).
- [x] Rebuild app image from local commit `49310553`; fresh image Alembic head is `20261030_shared_study_streak`; local database still records `20261007_doc_material`.
- [x] Confirm `20261007_doc_material` is the revision ID declared inside `20261007_document_content_material_link.py`, not a missing migration file.
- [~] Compare full table definitions, constraints, indexes, defaults, and sequence behavior; review the four pending migrations against the actual local schema and source data.
- [ ] Rehearse a selective data-only import against a disposable database without restoring Supabase-managed schemas or replacing the current local schema.
- [ ] Import approved application data into local PostgreSQL only after rehearsal and backup verification.
- [ ] Verify imported account login, row counts, foreign-key integrity, and sequence next values.
- [ ] Update the walkthrough and QA record with actual import and browser/login evidence.
- Guardrail: Supabase remains read-only; no full-archive restore; no production changes; do not run `alembic upgrade head` on the working local DB until the pending migrations and their preconditions are reviewed.

## AI tutor identity and architecture checkpoint (2026-10-29)

- [x] Morio identity: main document-tutor prompt, scoped E2EE prompt, student-facing Home/document/chat labels, and `@Morio` mention updated. Internal Ada-named routes/functions remain compatibility details. Frontend build, identity contract, Chat UX Contract, E2EE security, and full responsive/offline/cross-system browser regression passed on runtime commit `fe8bbbb195d2090c481052172b8af5ec9176e9bc` in [run 40856781684](https://github.com/apexstudying-cmd/prepza/actions/runs/40856781684).
- [x] Added a Morio identity regression contract to `scripts/test_morio_identity_contract.py` and wired it into Student Frontend Contract CI.
- [~] Study retrieval/RAG: persisted page text and SQL-enforced owner/exact-cohort publication permissions remain in place. The backfill now repairs partial or stale indexes by comparing the full page count, page numbers, page text, content hash, source version and extractor version; exact current indexes are skipped. `page_index_matches` has a regression covering complete matches, partial rows, changed page text and stale source versions. Current-main AI economics validation passed 81 focused tests plus Python compilation and AI job recovery invariants on [run 40880817272](https://github.com/apexstudying-cmd/prepza/actions/runs/40880817272) at `546727dc1d6846599963af2355a80586a80ef6d6`; the full release-browser/disposable-PostgreSQL/offline journey passed on the same SHA in [run 40880817228](https://github.com/apexstudying-cmd/prepza/actions/runs/40880817228). Remaining: controlled staging migrations, reviewed native-only backfill against existing ready PDFs, and human-reviewed representative-course retrieval/citation faithfulness. No production embedding API is enabled.
- [x] Documented system prompts, MCP tools, access boundaries, guardrails, cache/router behavior, and observability in `docs/DAY10_TECHNICAL_DOCUMENTATION.md`.
- [~] AI/HTTP observability: server-owned `X-Request-ID` correlation, privacy-filtered AI/HTTP event logging, admin threshold view, and content-free Sentry scrubber remain implemented. Current-main AI economics validation passed 81 focused tests including observability coverage, Python compilation and AI job recovery invariants on [run 40880817272](https://github.com/apexstudying-cmd/prepza/actions/runs/40880817272) at `546727dc1d6846599963af2355a80586a80ef6d6`; full browser/cross-system QA passed on the same SHA in [run 40880817228](https://github.com/apexstudying-cmd/prepza/actions/runs/40880817228). Remaining: controlled staging migration, actual Sentry notification delivery, browser/provider request-ID propagation and MCP tool audit logs. No external paging or production delivery is claimed.
- Guardrail: use mocked embeddings in CI; do not make billable OpenAI embedding calls, live payments, or GPU workloads without explicit approval.

## Local developer tooling checkpoint (2026-10-28)

- [x] Install and verify AWS CLI v2.39.0 in the Windows user-local install location; official script and downloaded MSI signatures verified.
- [x] Configure AWS CLI profile `prepza-dev` with application default region `eu-north-1`; browser login and `sts get-caller-identity` succeeded. Never record identity output or credentials here.
- [x] Configure AWS Agent Toolkit in `us-east-1`; available-skills listing succeeded.
- [x] Record sanitized setup state, agent detection, incomplete Codex MCP setup, safety limits, and follow-up steps in [AWS Agent Toolkit Setup](ops/AWS_AGENT_TOOLKIT_SETUP.md).
- [ ] Inspect and reconcile official AWS starter rules and MCP profile configuration with existing project/agent rules; preserve existing instructions and unrelated MCP entries.
- [ ] Verify read-only AWS MCP access in the actual coding agent before inventory work. The current ChatGPT conversation is not automatically connected to the local MCP server.
- Guardrail: no AWS resource provisioning, purchases, production deployment, billable AI calls, or GPU workloads without explicit approval.



## 1. Repository and audit work
- [x] Day 1 launch audit
- [x] Day 2 functionality-readiness audit
- [x] Day 3 admin route reconciliation
- [x] Day 4 student-screen source audit
- [x] Day 5 runtime dependency/schema reconciliation
- [x] Day 7 auth/session/ownership/offline/realtime/failure audit
- [x] Day 8 runtime/storage/database/migration/jobs/backups/self-hosting audit
- [x] Day 9 freeze/regression and launch-contract CI work
- [x] Day 10 initial repository-grounded technical reference (historical snapshot; not the final deep application walkthrough)
- [x] Final deep technical app study and source-grounded frontend/backend architecture map added at `docs/architecture/VERIFIED_SYSTEM_WALKTHROUGH_2026-10-27.md`; reconcile all QA records against the latest browser evidence before final freeze.
- [x] OpenAI-only provider/dependency cleanup
- [x] Direct-to-main workflow retained
- [x] Re-run full launch-contract CI after latest Alembic/Docker/Study Hub changes — GitHub Actions passed on code commit `6c88a908c5088d23f869d6a564b9ff1c90b8caed`

## 2. Local Docker/runtime
- [x] Align Docker runtime with Python 3.13
- [x] Build app image
- [x] Build realtime image
- [x] Start PostgreSQL 17
- [x] Start Redis 8
- [x] Verify PostgreSQL health
- [x] Verify Redis health
- [x] Identify stale 15-table local database
- [x] Remove disposable local PostgreSQL/Redis volumes
- [x] Create fresh local database
- [x] Run Alembic upgrade head on empty database
- [x] Verify current Alembic head = 20261005_chat_attach_source_doc
- [x] Verify 108 public tables including Alembic bookkeeping
- [x] Start Flask app
- [x] Start realtime
- [x] Test actual Flask HTTP endpoints through the disposable PostgreSQL QA suite
- [x] Test local realtime authentication/connection
- [x] Test Redis-backed realtime/chat, including worker and cross-process client delivery
- [x] Test representative student flows through the 74-case local QA suite
- [ ] Test representative AI flow with controlled credentials
- [x] PostgreSQL backup/restore rehearsal with restored-database application smoke tests passed in GitHub Actions run [8](https://github.com/apexstudying-cmd/prepza/actions/runs/40329949883)

## 3. Database migrations
- [x] Add Alembic dependency/configuration
- [x] Add Alembic environment
- [x] Add schema-only local baseline
- [x] Fix literal newline corruption in baseline SQL
- [x] Add 20261002_baseline
- [x] Add 20261002_user_model
- [x] Document fresh database migration
- [x] Document existing database verification/stamping rules
- [x] Prove fresh local bootstrap
- [~] Reconcile/document historical migrations versus the current Alembic deployment procedure
- [x] Test a representative future Alembic migration: Shop schema upgrade passed in [Existing Database Migration Rehearsal run 40514771584](https://github.com/apexstudying-cmd/prepza/actions/runs/40514771584); production-like restored snapshot remains a separate optional confidence check
- [x] Upgrade a populated prior-Alembic-revision database to current head and verify schema/data invariants in [PostgreSQL Backup Restore Rehearsal run 40712703724](https://github.com/apexstudying-cmd/prepza/actions/runs/40712703724) (passed 2026-10-28); this includes Shop tables/payment columns and preserved existing document data. A sanitized production-like historical snapshot is still useful additional confidence, not claimed by this CI fixture.
- [ ] Establish production migration checklist
- [ ] Test migration procedure against a disposable restored database
- [ ] Never stamp production/self-hosted DB without independent schema verification

## 4. Production DB/self-hosting
- [ ] Decide self-hosted PostgreSQL topology only after measured requirements justify it
- [ ] Provision production database only after explicit approval
- [ ] Secure database access
- [ ] Configure secrets
- [ ] Back up before schema changes
- [x] Restore backup into disposable PostgreSQL 17 database in GitHub Actions
- [x] Verify restored schema/data and Alembic state
- [x] Run Flask application smoke tests against restored data (`/health`, database-backed `/universities`, SQLAlchemy sentinel read) — [PostgreSQL Backup Restore Rehearsal run 8](https://github.com/apexstudying-cmd/prepza/actions/runs/40329949883), 2026-10-26
- [ ] Run migration procedure against production-like database
- [ ] Verify final migration revision
- [ ] Document rollback/recovery
- [ ] Complete real restore rehearsal
- [ ] Establish backup destination/retention/encryption
- [ ] Define RPO and RTO

## 5. Redis/realtime/queues
- [x] Redis Compose service
- [x] Redis health check
- [x] Redis URL wiring
- [x] Socket.IO realtime service
- [x] Redis-backed realtime/chat architecture
- [x] Chat event acknowledgement/recovery
- [x] Single-instance fallback
- [x] Exercise Redis-backed realtime locally
- [x] Verify real chat worker survives Redis restart and resumes delivery in GitHub Actions [run 3](https://github.com/apexstudying-cmd/prepza/actions/runs/40329059178)
- [~] Verify queue depth/worker recovery
- [ ] Define production Redis persistence/memory policy
- [ ] Verify production Redis monitoring
- [ ] Verify rate limiting under realistic traffic
- [ ] Verify multi-instance realtime if scaling horizontally

## 6. R2/object storage
- [x] Provider-neutral R2-compatible helper
- [x] Presigned operations in code
- [x] Supabase Storage fallback intentionally retained
- [ ] Configure real R2 test credentials
- [ ] Test upload/read/delete/head
- [ ] Test presigned GET/PUT
- [ ] Test private-object access
- [ ] Test podcast audio upload
- [ ] Establish storage lifecycle/retention
- [ ] Measure storage costs
- [ ] Migrate remaining legacy storage after R2 proof
- [ ] Remove legacy fallback only after evidence

## 7. SES/email
- [x] SES integration
- [x] BASE_URL verification link path
- [ ] Configure test sender/domain
- [ ] Verify sender/domain and credentials
- [ ] Test signup verification
- [ ] Test password recovery
- [ ] Test failure handling
- [ ] Verify production quota
- [ ] Verify monitoring

## 8. Paystack/payments
- [x] Paystack integration
- [x] Subscription/entitlement accounting
- [x] Provider/reference records
- [ ] Verify test/live separation
- [ ] Configure controlled test credentials
- [ ] Test checkout
- [ ] Test webhook signature verification
- [ ] Test entitlement activation
- [ ] Test cancellation/refund/failed payment
- [ ] Verify payment/webhook idempotency
- [ ] Verify live account configuration
- [ ] Document recovery/support procedure

## 9. AI/OpenAI
- [x] OpenAI-only provider boundary
- [x] Current model identifiers represented
- [x] Generation fingerprints
- [x] Exact artifact reuse
- [x] Generation-family collapse/leases/recovery
- [x] Quota/economics accounting
- [x] Per-generation ceilings
- [x] General AI stale-job recovery
- [ ] Verify controlled real OpenAI credentials
- [ ] Test supported generation types against real provider
- [ ] Verify timeout/error/retry handling
- [ ] Measure real token/cost economics
- [ ] Verify monthly allowances
- [ ] Verify artifact reuse does not duplicate provider calls
- [ ] Monitor AI spend and establish alerts

## 10. Kokoro/GPU
- [x] Separate Kokoro control/worker architecture
- [x] PostgreSQL job claiming
- [x] Worker identity/fencing
- [x] Speaker mapping
- [x] Duration correction/verification
- [x] R2 upload path
- [x] GPU autoscaling safety code
- [x] Autoscaler example remains dry-run/manual
- [ ] Test worker locally if feasible
- [ ] Test worker authentication/claim/progress/completion
- [ ] Test failure/recovery
- [ ] Test R2 audio upload
- [ ] Measure CPU performance
- [ ] Measure candidate GPU performance
- [ ] Determine actual launch podcast workload
- [ ] Only then decide whether rented GPU is justified
- [ ] If GPU is used, configure spend/price/worker/credit/idle safety limits

## 11. Security
- [x] Session-version invalidation
- [x] Socket authentication/session checks
- [x] Ownership/privacy checks
- [x] E2EE single-device boundary documented
- [x] Private identity key remains client-side
- [x] Security headers
- [ ] Verify HTTPS/security headers live
- [ ] Verify secrets are not exposed
- [ ] Verify production DB and Redis are not public
- [ ] Review firewall and SSH hardening for self-hosting
- [ ] Review dependency vulnerabilities
- [ ] Design/verify required RLS policies; never enable blindly
- [x] Run authenticated/unauthenticated endpoint checks in local QA/runtime tests
- [~] Test account isolation/logout/deletion; broad FK cleanup audit remains
- [x] Re-run E2EE regression after protocol/storage changes

## 12. Render-first deployment
- [x] Paid VPS migration paused while budget is constrained
- [x] Render-first testing direction established
- [x] Docker runtime proven locally
- [ ] Confirm Render capacity availability
- [ ] Deploy exact tested main commit
- [ ] Verify PostgreSQL/Redis configuration
- [ ] Verify Flask health/realtime/PWA
- [ ] Verify external providers with controlled usage
- [ ] Run functional smoke test
- [ ] Run progressive load test
- [ ] Record CPU/RAM/database/Redis/latency/error evidence
- [ ] Compare measurements with budget
- [ ] Decide whether self-hosting is justified
- [ ] Do not purchase VPS/GPU merely because code supports it

## 13. Self-hosted VPS if justified
- [ ] Select provider/region from measured requirements
- [ ] Provision server
- [ ] Update OS
- [ ] Create non-root user and SSH keys
- [ ] Configure firewall
- [ ] Install Docker and Compose
- [ ] Configure secrets
- [ ] Configure reverse proxy/DNS/HTTPS
- [ ] Start PostgreSQL and Redis
- [ ] Run verified Alembic migration
- [ ] Verify backup/restore
- [ ] Start app/realtime
- [ ] Configure monitoring/backups
- [ ] Run smoke/load tests
- [ ] Rehearse rollback
- [ ] Only then consider public launch

## 14. Monitoring/operations
- [x] Sentry integration
- [x] Admin/provider telemetry
- [ ] Verify live Sentry ingestion
- [ ] Define CPU/RAM/disk alerts
- [ ] Define DB connection alert
- [ ] Define Redis health/memory alert
- [ ] Define AI spend and queue-depth alerts
- [ ] Define error-rate/latency alerts
- [ ] Create operational runbook
- [ ] Test alert delivery

## 15. Capacity/load testing
- [x] Load-test scaffolding exists
- [ ] Obtain real staging/test URL
- [ ] Prepare safe test accounts
- [ ] Define workload profile
- [ ] Run baseline and increasing-concurrency tests
- [ ] Record latency/error/CPU/RAM evidence
- [ ] Record PostgreSQL/Redis behavior
- [ ] Record AI/provider usage separately
- [ ] Identify bottleneck
- [ ] Repeat after optimization
- [ ] Define conservative launch capacity
- [ ] Roll out in controlled cohorts

## 16. Launch smoke test
- [ ] Signup
- [ ] Email verification
- [ ] Login/logout/session invalidation
- [ ] Onboarding persistence
- [x] Study Hub — PostgreSQL runtime, multi-document/content/generated-artifact offline journeys and browser replay passed in release browser run [40502457332](https://github.com/apexstudying-cmd/prepza/actions/runs/40502457332) on runtime commit `e1d9ef42b533c9fb3fb14de2a4a3d66e30714015`
- [ ] Document upload/read
- [x] Offline behavior — release browser run [40502457332](https://github.com/apexstudying-cmd/prepza/actions/runs/40502457332) passed online/offline generated-artifact journeys; do not infer every browser/device combination
- [ ] AI summary/flashcards/quiz/mind map
- [ ] Podcast script/audio
- [~] Chat/realtime/E2EE — local distributed realtime + browser WebRTC/media gate green; E2EE identity lifecycle still pending
- [ ] Payment/subscription entitlement
- [ ] Account deletion
- [ ] Admin access
- [ ] In-scope B2B flows
- [ ] Monitoring/error reporting
- [ ] Backup/restore

## 17. Controlled launch
- [ ] Internal test
- [ ] 10–20 students
- [ ] 50–100 students
- [ ] 250–500 students
- [ ] Broader release
- [ ] Monitor errors, CPU/RAM, DB, Redis, AI spend, storage and recovery at every stage

## 18. Future/non-launch work
- [ ] Multi-device E2EE protocol version
- [ ] More advanced infrastructure autoscaling
- [ ] Full legacy storage removal after migration
- [ ] Additional AI/provider benchmarking
- [ ] Nonessential UI polish
- [ ] Additional marketplace/B2B features

## 19. Immediate execution queue
1. [x] Finish local PostgreSQL/Alembic bootstrap
2. [x] Start local app/realtime/Redis/PostgreSQL stack
3. [x] Verify actual local HTTP endpoints through full QA/runtime tests
4. [x] Verify local realtime behavior, including Redis worker and cross-process client delivery
5. [x] Verify the new Study Hub runtime CI workflow — [release browser run 40502457332](https://github.com/apexstudying-cmd/prepza/actions/runs/40502457332) passed
6. [x] Complete browser-to-browser WebRTC media gate
7. [x] Complete browser/offline Study Hub activity lifecycle coverage
8. [x] Complete multi-document/document-byte/generated-artifact offline persistence gate — release browser run [40502457332](https://github.com/apexstudying-cmd/prepza/actions/runs/40502457332) passed
9. [x] Complete storage/data-integrity backup and restore gate — PostgreSQL backup/restore run [40329949883](https://github.com/apexstudying-cmd/prepza/actions/runs/40329949883) passed
10. [x] Browser/offline, B2B browser-to-ledger and recovery/idempotency scenarios passed in run [40502457332](https://github.com/apexstudying-cmd/prepza/actions/runs/40502457332); external provider-side verification remains separate and NOT_TESTED
11. [ ] Run full clean-environment regression/freeze suite
12. [ ] Perform controlled external-provider verification
13. [ ] Run measured staging/load tests after functional/browser gates are green
14. [ ] Decide infrastructure from evidence and budget
15. [ ] Only after freeze, execute Render/VPS deployment work

## 20. Repeatable release QA system
1. qa/release_manifest.json is the feature-trace source of truth.
2. scripts/qa_trace.py verifies declared frontend/backend/database/test/CI links exist.
3. A source trace is not a runtime certification; GREEN requires executed evidence.
4. Every newly released feature must declare its execution path and required runtime tests before it can be called GREEN.
5. actualtest.md records executed evidence; notes.md records engineering reasoning/history; this file records current remaining work.
6. When a gate changes state, update all three records on main rather than relying on chat memory.
7. New gaps discovered during tracing are added here before unrelated work continues.

### Current release-gate queue
- [~] Repeatable QA registry — structural trace implemented; final cross-document reconciliation and clean full regression remain open.
- [x] E2EE security regression — current runtime commit `e1d9ef42b533c9fb3fb14de2a4a3d66e30714015` passed [E2EE Security Regression](https://github.com/apexstudying-cmd/prepza/actions/runs/40502457061); broader multi-device protocol remains outside launch scope.
- [x] Personal streak — dedicated PostgreSQL regression is recorded PASS in `qa/release_status.json`; broader shared streak remains intentionally NOT_RELEASED.
- [~] Shared Streak — now in launch scope by user request. Backend routes are registered from chat runtime startup and the chat-header control is wired through the frontend build patch. Focused contract CI and frontend/browser regressions are pending; canonical Alembic schema ownership, lifecycle/concurrency tests, and a two-user browser journey remain open.
- [x] Browser/offline Study Hub lifecycle — reload, visibility, inactivity, offline/reconnect and cross-screen activity coverage passed; see `qa/release_status.json`.
- [x] Storage/backup/restore — PostgreSQL backup restore and application smoke test passed in run [40329949883](https://github.com/apexstudying-cmd/prepza/actions/runs/40329949883).
- [~] Cross-system journeys — browser/offline, payment webhook recovery/idempotency, B2B ledger and realtime reconnect evidence are green; external provider-side execution and final consolidated clean regression remain.
- [x] CI — current release browser workflow passed on runtime commit `e1d9ef42b533c9fb3fb14de2a4a3d66e30714015` in run [40502457332](https://github.com/apexstudying-cmd/prepza/actions/runs/40502457332); external-provider gates are separate.
- [ ] Clean full regression — rerun after all remaining gates are green.
- [x] Deep technical app study + source-grounded frontend/backend architecture map — added in `docs/architecture/VERIFIED_SYSTEM_WALKTHROUGH_2026-10-27.md`; final cross-document consistency review remains before freeze.
- [ ] Final freeze — exact commit, CI, browser, docs, migration and recovery evidence.

## 21. Maintenance rules
1. Evidence before checkbox.
2. Code/scaffolding does not equal production proof.
3. Backup is not complete until restore is tested.
4. Migration is not complete until tested on a disposable database.
5. Never run destructive production DB commands without recovery planning.
6. Historical migrations remain historical unless architecture is deliberately changed.
7. New schema changes should use the current Alembic process unless explicitly documented otherwise.
8. Never enable GPU autoscaling merely because code exists.
9. Never purchase a VPS merely because configuration exists.
10. Prefer measured capacity over guesses.
11. Keep launch scope frozen unless testing exposes a launch-required defect.
12. Update this file on main whenever a tracked item materially changes.
13. Add newly discovered future work here before unrelated work.
14. Record abandoned work rather than silently deleting it.
15. Verified repository/runtime evidence outranks old assumptions.


## 29. 2026-10-19 — Offline Library patch-script regression

- Root cause found in the ordered frontend prebuild transformations: `apply_offline_data_foundation.py` wraps the shared `api<T>` request path in `try/catch`, changing the successful `return body as T` indentation from two spaces to four. The following offline queue transformer retains that nesting, while `apply_offline_study_library.py` previously required the exact two-space string. This is a transformation-order/anchor-contract bug, not evidence that the offline feature itself has stopped working.
- [x] Make the Library save-hook insertion recognize the successful return with flexible indentation and preserve the surrounding scope.
- [x] Add focused tests for original and `try/catch`-wrapped helpers, indentation preservation, idempotence, and a clear error when the expected return is absent.
- [x] Add the focused regression test to the Frontend Build workflow.
- [~] Wait for GitHub Actions on commit `5f012fa464407b2b5778f08259a25efab5acde5d`; at documentation time the runs were queued, so the fix is **not yet CI-verified**.
- [ ] Once CI is green, pull main locally and rerun the actual Windows prebuild/build against the user's existing working tree. Preserve all uncommitted local changes; do not reset or overwrite `App.tsx`.
- [ ] Audit the remaining prebuild scripts for exact-text anchors, safe repeatability, and deterministic output; add focused tests for the highest-risk transformations before broad refactoring.
- [ ] Only after frontend build succeeds, rebuild the production-style Docker image and run the offline artifact browser regression. Do not mark the offline artifact gate PASS from a successful TypeScript build alone.


## Definition of launch-ready

code passes + database is recoverable + storage is recoverable + payments are verified + email works + realtime works + AI cost controls work + monitoring works + load-test evidence exists + rollback/recovery works.

Current status: not yet launch-ready. Local runtime/bootstrap is substantially proven; production infrastructure and external-provider evidence remain outstanding.


## 22. Persistent release-gate status — 2026-10-07

The machine-readable release source of truth is now **`qa/release_status.json`**. It records the latest verified commit, every tracked release gate, its status, evidence, blockers, and next actions.

Current release state: **BLOCKED**.

New evidence reconciled into the tracker:
- Browser-to-browser WebRTC/media gate: **PASS**.
- Study Hub PostgreSQL runtime gate: **PASS (6/6)**.
- Production-style Docker app/frontend build: **PASS**.
- Full disposable PostgreSQL/Alembic QA: **PASS (74/74)**.
- E2EE identity lifecycle: **IN PROGRESS**.
- Personal streak deep regression: **IN PROGRESS**.
- Shared Streak: **IN PROGRESS**. Launch scope was approved on 2026-10-28; route registration, a chat-header UI, and Alembic revision `20261030_shared_study_streak` are on main. Continue with PostgreSQL lifecycle/concurrency tests and a two-user browser journey; do not mark PASS from structural checks alone.
- Browser/offline Study Hub lifecycle: **NOT TESTED**.
- Backup/restore, cross-system journeys and the prior Shop migration rehearsal have passing evidence; the new shared-streak migration rehearsal and final consolidated clean regression remain open.
- 400-user performance: **DEFERRED** until functional/browser/recovery gates are green.

Do not infer completion from an old checkbox or historical note. `qa/release_status.json` and the latest evidence entries in `actualtest.md` are authoritative for current state.


## 23. 2026-10-07 — Next browser gate: real offline content and artifacts

The Study Hub activity/offline lifecycle gate is now green. The next browser gate is deliberately stronger: `scripts/test_browser_study_hub_offline_content.py`.

Run it only after syncing `main` and rebuilding the Docker app so the frontend fixes are actually served.

Required evidence before marking this gate PASS:
- multiple real document Blobs open offline;
- all saved documents survive offline reload;
- summary, flashcards, quiz and mind map open from cached ready artifacts across multiple documents;
- podcast metadata and binary audio resolve locally;
- no generation POST is attempted while offline;
- application offline storage limits remain intact.

Do not call the overall offline feature frozen until this gate passes.


### 2026-10-07 — Offline content gate found a real IndexedDB migration defect

The first execution of the real offline content/artifact browser gate exposed a genuine shared IndexedDB schema issue before its document assertions ran: `prepza-offline-v2` could exist at version 3 with only `savedStudyHub`, while generated-material replay expected `generatedMaterials` and `generatedAudio`. This was fixed on `main` with a version-4 migration that creates all three stores regardless of which offline module opens the database first, including upgrading existing v3 databases.

The next action is therefore unchanged but more important: rebuild the app and rerun `scripts/test_browser_study_hub_offline_content.py`. Do not mark the gate PASS until the full multi-document/artifact/offline-reload/no-generation-POST assertions pass.


## 24. 2026-10-07 — Admin Study Hub gate execution exposed test-isolation assumptions

The first execution of `scripts/test_browser_admin_study_time.py` produced **4 failed, 1 passed, 1 teardown error**. This is not yet evidence of a production Study Hub/admin regression. Source inspection confirmed that `/admin/operations` intentionally reports aggregate Study Hub seconds across **all non-admin students**, while the first version of the browser gate assumed its three fixture users were the only students in the database.

The observed values (155 vs 45, 43310 vs 43200, 140 vs 30, 220 vs 110) therefore came from comparing a global aggregate with a fixture-local expectation. The 12-hour ceiling is per student, so a global admin total can legitimately exceed 43,200 seconds when multiple students are present.

The teardown error exposed the deliberate non-cascading `UserKey.user_id` FK. The test cleanup was hardened to commit fixture-owned `UserKey` rows before parent-user deletion, rather than changing the production FK contract.

The gate has now been corrected to:
- reset only its fixture StudyTimeLog rows before isolated cases;
- compare global admin totals against a live baseline;
- assert the exact fixture student's admin top-student row;
- verify admin-account study rows do not increase the global student aggregate; and
- perform child E2EE-key cleanup before fixture-user deletion.

**Next action:** rerun the corrected gate on the rebuilt/current app. If it still fails, treat the new result as a real backend/browser regression and trace the actual query/reconciliation path. Do not weaken `/admin/operations` to satisfy the test.


## 2026-10-07 — Current admin Study Hub browser gate blocker

The corrected `scripts/test_browser_admin_study_time.py` has now been rerun from the disposable Docker QA container.

- Result: **1 passed, 4 failed**.
- The four failures all time out at Playwright navigation to `http://app:5000/` with `wait_until="commit"`.
- The preceding `POST /login` succeeds, so the four cases never reach their Study Time assertions.
- The root route is the Flask `/` handler serving the built frontend `index.html`.

**Current action:** isolate the HTTP response for `/` from inside the temporary QA container and explain the navigation timeout before modifying Study Time logic or weakening the browser gate.

The release tracker remains authoritative: `admin_study_time_visibility` is **IN_PROGRESS**. The separate offline content/artifact gate is also still pending after the IndexedDB v4 migration fix and must be rerun independently.


## 25. 2026-10-18 — Mind Map ready-artifact replay diagnosis and deferred deep study

### Current browser evidence
The user ran `python scripts/test_browser_study_hub_offline_content.py -q` on checkout `400a6ce` after rebuilding the app. My Study local document opening and the API fixture contract passed. Existing ready Summary, Flashcards and Practice Questions rendered. Mind Map did not render its existing `Offline branch` payload and remained on the map-depth configuration screen. No canonical material GET for Mind Map was observed, and the test recorded no material-generation POSTs. The generated-artifact browser gate remains **NOT TESTED**, not PASS.

### Source-level root cause identified
The active build runs `tools/apply_generation_ui_build.py`, which wires the screen from `StudyGenerationScreensClean.tsx`. The build then executes `tools/apply_study_generation_polish.py`, whose replacement template overwrites `MindMapGenerationScreen`. The selected-ready-material replay effect existed in the component source but was missing from the replacement template, so the build erased the fix before serving the UI.

The template was updated in commit `ea149abe` to retain the selected ready-material GET/replay effect. A focused contract test was added in commit `ce7a0afd` to execute the transformer in an isolated temporary tree and assert that the replay wiring survives. Neither the new focused test nor the post-fix real-browser gate has yet been executed in the user's rebuilt checkout; no pass is claimed.

### Next action
Sync current `main`, rebuild the app so the prebuild transforms run, execute the focused frontend generation contract tests, then rerun `scripts/test_browser_study_hub_offline_content.py -q`. Do not weaken the browser assertions, call AI generation, or mark the offline artifact gate green until the complete post-fix run passes.

### Documentation deliverable boundary
The checked-in `docs/DAY10_TECHNICAL_DOCUMENTATION.md` remains an initial reference audited against commit `b63df104` dated 2026-10-01. That historical documentation checkbox does **not** close the separately tracked deep technical app study and complete architecture diagram. Keep that deliverable pending until functional/browser/recovery gates pass, then update the walkthrough and diagram against the verified source before final freeze.


## 26. 2026-10-18 — Current GitHub Actions verification blocker

GitHub's Actions API lists **11 workflows** for commit `15cffb59e6834b746a0892aa5fd41869a213ce85`; each reported `conclusion=failure` within about three seconds of creation. The workflow-job API returned `steps=null` and `logs_url=null`, and fetching decoded job logs returned `BlobNotFound`.

This is a real failed CI state, but the available evidence does not show whether the cause is in the repository code or GitHub Actions runner/log availability. Do not classify those failures as a source-code defect without actionable logs; equally, do not leave the CI gate marked PASS.

**Next action:** retrieve useful job logs or rerun the workflows after confirming runner/log availability. In parallel, perform the local focused generation-contract test and post-fix browser gate. The final freeze remains blocked until CI is resolved and all other release-scoped gates have fresh evidence.

## 27. 2026-10-18 — Updated browser evidence: replay passes once, then a card click is intercepted

### Environment and result
The user synchronized `main` at `cf181e4`, ran the focused pytest command from the Windows host, rebuilt and recreated the Docker app, and then ran `python scripts/test_browser_study_hub_offline_content.py -q`. The Docker build passed. The local pytest command did **not** collect tests: importing `app.py` during module collection ran database schema initialization and attempted to resolve the container-only hostname `postgres` from Windows. It failed before assertions ran; this is an environment/import-coupling issue, not a failed assertion.

The contract test now imports Flask's `app` inside only the backend-route test, so the source-only regression can be selected without booting the backend. That import-isolation change is in commit `d4dd452c`; the intended host command is `python -m pytest -q tests/test_frontend_ai_generation_contract.py -k mind_map_replay`. This command is not yet locally verified.

### Browser evidence
- My Study document reopened from IndexedDB without document-detail or reading GETs.
- `GET /documents` exposed all three fixtures and all five ready material types.
- Existing Summary, Flashcards, Practice Questions **and Mind Map** rendered for Offline Economics Notes, confirming the original missing-template replay path now works for at least that document in the rebuilt app.
- Existing Summary, Flashcards and Practice Questions rendered for Offline Statistics Notes.
- The next Mind Map card for Offline Statistics Notes was visible and stable, but Playwright could not click it because a different `<div>` intercepted pointer events. The test stopped before the remaining materials/documents and later offline assertions. Therefore the full generated-artifact browser gate still has not passed.

### Diagnostic and cautious next step
Commit `6355db53` adds an additive DOM hit-test report to the browser test's click-failure message. It records the target and the elements at its center point, including tag, class, bounding rectangle, positioning, `z-index` and `pointer-events`. This is intended to identify the real obstruction rather than use `force=True` or weaken the UI-level test. The new diagnostic has not yet been run.

### Source-of-truth/duplication follow-up
The incident also exposed duplicated authority: the checked-in component contains a version of `MindMapGenerationScreen`, while `tools/apply_study_generation_polish.py` fully replaces it during prebuild. The immediate safe fix updated the active replacement template and added a test that executes it. Track a follow-up to promote the intended polished component into the canonical TypeScript source and reduce the transformer to a narrow, idempotent patch or validator. Do this carefully after the current browser regression is resolved, then rebuild and rerun the relevant gates; do not attempt a large build-system refactor in the same change as the active click blocker.

**Next:** pull current `main`; run the focused source-transform test with `-k mind_map_replay`; rerun the browser gate (the latest changes only alter tests/diagnostics, so the already rebuilt runtime source remains applicable); inspect the new hit-test details and fix the owning overlay/layout or state bug. Do not use forced clicks.

## 28. 2026-10-18 — Podcast selected-artifact identity and offline replay

The latest user run passed the repaired My Study layout and all 12 Summary/Flashcards/Practice Questions/Mind Map replays, including the private/cacheable canonical GET contract and zero generation POSTs. It then failed at podcast readiness. DOM output showed the custom player from `PodcastGenerationScreen` and audio source `/offline-fixture-audio/0`. The active component was requesting `/podcast-audio` without the selected ready material ID; its custom Play button had no accessible name.

The fix is now committed on `main`: selected canonical podcast material is fetched and validated first, all audio status/poll/start/retry/recovery requests preserve its `material_id`, the custom control has a Play/Pause accessible name, the build-time cache patch recognizes query strings, offline replay is not blocked by a failed usage refresh, and job recovery cannot override the selected artifact. Regression tests assert the selected audio ID and offline Blob replay.

### Next verification

1. Pull latest `main`.
2. Run `python -m py_compile scripts/test_browser_study_hub_offline_content.py tests/test_frontend_ai_generation_contract.py`.
3. Run `python -m pytest -q tests/test_frontend_ai_generation_contract.py -k podcast_replay`.
4. Rebuild and recreate `app` with `docker compose -f docker-compose.vps.yml build app` and `docker compose -f docker-compose.vps.yml up -d --force-recreate app`.
5. Run `python scripts/test_browser_study_hub_offline_content.py -q` and require exact podcast material identity, descriptor/audio Blob caching, offline replay, offline reload, and no-generation-POST assertions to pass.

This browser gate remains **IN_PROGRESS**, and release remains **BLOCKED**, until the rebuilt runtime passes. Do not use force-click, bypass the online/offline assertions, or claim PASS from source inspection alone.


## 21. Release gate update — 2026-10-26

Verified code commit: `6c88a908c5088d23f869d6a564b9ff1c90b8caed`.

The following GitHub Actions evidence is green on this exact code commit:

- [Release Browser and Cross-System Regression run 41](https://github.com/apexstudying-cmd/prepza/actions/runs/40324221821): production Docker image build, disposable PostgreSQL/Redis, Alembic migration, mobile/tablet responsive browser checks, full disposable PostgreSQL QA, online/offline and generated-artifact browser journeys, responsive screenshot upload.
- [Frontend Build run 2865](https://github.com/apexstudying-cmd/prepza/actions/runs/40324221443).
- [E2EE Security Regression run 2974](https://github.com/apexstudying-cmd/prepza/actions/runs/40324221387).
- [Realtime Runtime Regression run 2223](https://github.com/apexstudying-cmd/prepza/actions/runs/40324221275).
- [Screen Loading Audit run 2086](https://github.com/apexstudying-cmd/prepza/actions/runs/40324221236), plus Release QA Trace and student/chat/admin/B2B/AI/Kokoro contract checks.

Newly evidenced PASS gates: mobile responsive visual, the cross-system journeys covered by this workflow, Study Hub offline content/generated-artifact browser journey, and release CI workflows. This is CI/browser evidence, not proof of every physical device or every live provider integration.

Still blocking release: rehearse the new shared-streak migration on a populated database, complete controlled external-provider verification, resolve B2B viewability scope, run the final clean regression, and finish the source-grounded documentation audit. Shared streak is now IN_PROGRESS. The 400-user load test remains DEFERRED. No deployment or release freeze is authorized by these results.


## 22. Existing-database migration rehearsal — 2026-10-26

The new [Existing Database Migration Rehearsal](https://github.com/apexstudying-cmd/prepza/actions/runs/40327691259) passed on code commit `4584de061162a5dc010b03847d4d09a7aea81e1c`.

The workflow builds the production app image, creates an isolated PostgreSQL 17 database, migrates it to the documented prior revision `20261005_chat_attach_source_doc`, inserts representative existing document-content and generated-material rows, upgrades to `20261007_doc_material`, and verifies:
- the existing document and generated-material records retain their content;
- old content remains valid with a NULL `material_id`;
- the migration adds the expected nullable `material_id` column and foreign key;
- assigning a valid material link persists successfully;
- the database reaches the expected Alembic head.

The CI fixture is disposable and is removed after the run. It proves the tested Alembic revision-to-revision upgrade path; it is not a claim that a real production snapshot was restored. Live provider verification and remaining recovery/final regression gates remain open.


## 23. Redis worker outage/reconnect rehearsal — 2026-10-26

The [Redis Worker Reconnect Recovery run 3](https://github.com/apexstudying-cmd/prepza/actions/runs/40329059178) passed on code commit `9d041e5c60a2bff2ea6379acae61d51e780afd65`.

The test started the real `chat_event_worker.py`, restarted a disposable Redis 8 container while the worker was active, then verified the worker stayed alive, published a post-restart chat event to the right conversation, and acknowledged the Redis Stream entry.

The first run reproduced a real bug: `_claim_stale_messages()` let a Redis connection-reset error escape, so the process died before reaching the existing retry handler around `XREADGROUP`. The fix catches transient connection/time-out errors in that stale-message reclaim path. The regression passed after the fix. This validates this specific recovery path; provider/webhook idempotency and restore-plus-application-smoke testing remain open.


## B2B advertising monetization verification — 2026-10-26

Audit: `docs/qa/B2B_MONETIZATION_AUDIT_2026-10-26.md`. Existing prepaid ledger, frozen pricing, consent/eligibility checks, frequency caps, keyed-event replay, and payment/refund contract checks are useful controls. B2B contract CI is not full advertiser-engine verification.

- [x] Implement 50%-visible for 1.5 continuous seconds impression qualification in `SponsoredOpportunityCard`, resetting when hidden/offscreen (code commit `b79bd0197c2b4dca786e5d9a22c687837105e625`).
- [ ] Browser-test timer reset and prove the resulting billable event reaches the disposable PostgreSQL ledger exactly once.
- [x] Backend requires a valid stable UUID event ID for impression/click submissions; B2B CI run 40350611960 passed the UUID validation test on code commit df1552801186bdb4f01821afb5d9569fe838238f.
- [ ] Wire the student-facing caller to reuse one UUID across retries and add endpoint/browser tests for network retries and duplicate billing.
- [x] Require UUID event IDs in backend impression/click routes and send stable impression/click IDs from the sponsored card (B2B workflow run `40351270116` passed).
- [ ] Raw click attempts separate from unique/billable clicks; define server-side debounce/abuse policy.
- [ ] Campaign report with CTR, unique reach/clicks, date/university filters, and CSV export without student-level identifiers.
- [ ] Define and verify campus attribution and outbound conversion attribution.
- [ ] Decide whether flat monthly placement fees and CPA/sprint packages are launch scope; current metering supports impression/click/push delivery, not proven CPA billing.
- [ ] End-to-end browser-to-ledger tests; rerun B2B workflow and disposable PostgreSQL regression on the resulting SHA.

The `b2b_monetization_integrity` release gate is IN_PROGRESS. Overall release remains BLOCKED until the evidence supports PASS.

## 2026-10-27 — B2B browser-to-ledger regression
- [x] Browser-to-ledger metering journey: run [40498397254](https://github.com/apexstudying-cmd/prepza/actions/runs/40498397254) passed on code commit `74f0f0380d731223ea791054350e3ba4abbc9fb6`, including the campus raw-click regression, retry without duplicate debit, viewability timer/offscreen behavior, attribution and JSON/CSV reports.
- [~] B2B monetization integrity remains open for independent viewability qualification and server-side abuse/debounce review; do not imply CPA/fixed-placement billing.
- [ ] External-provider verification remains untested until safe provider-side Paystack sandbox, SES, bounded OpenAI, R2 and audio/GPU evidence is recorded. No live payments or paid GPU jobs without explicit approval.
- [ ] Clean full regression after provider/recovery gates; 400-user performance remains deferred and release remains blocked.


## 2026-10-27 — payment recovery follow-up
- [~] Added a disposable-PostgreSQL regression for duplicate `refund.processed` Paystack webhook delivery and hardened the handler to persist processed refund identities. Test commit: `655e01b8f001ac54929d334950327ce2d759c3c9`; implementation: `3e26d22bf9ceaeadbc98e5f82311b6af02691109`.
- [ ] Confirm the current-main CI run passes the duplicate-refund regression and surrounding full disposable-PostgreSQL suite before treating webhook recovery/idempotency as verified.
- [ ] Keep Paystack sandbox, SES, OpenAI, R2 and audio/GPU provider checks separate; no live payment or billable GPU workload without explicit approval.


## 2026-10-27 — follow-up for current recovery and provider gates
- [ ] Verify current-main release browser run for commits containing the duplicate-refund identity fallback and server-side rapid-click debounce browser assertion. Do not mark the recovery or debounce sub-gates PASS until the full disposable-PostgreSQL/browser run finishes green.
- [ ] B2B viewability remains a product/security limitation: browser IntersectionObserver currently supplies the 50% / 1,500 ms signal; the backend does not independently observe viewport visibility. Keep B2B monetization IN_PROGRESS and do not describe viewability as tamper-proof. Decide on server-side challenge/rate/anomaly controls and document remaining client-trust assumptions before selling verified performance placements.
- [ ] External provider verification needs a non-production staging target and test-only credentials configured through the relevant secret manager: Paystack test-mode keys and staging webhook URL; SES verified test sender plus controlled mailbox; OpenAI test project with strict spend limit; dedicated R2 QA bucket/prefix and scoped credentials; audio/GPU worker health configuration. Never paste secret values into chat or repository. No paid GPU inference or live payments without explicit approval.


## 2026-10-27 — browser/recovery gate results
- [x] Recovery/idempotency coverage passed in [Release Browser and Cross-System Regression run 40502457332](https://github.com/apexstudying-cmd/prepza/actions/runs/40502457332) on runtime commit `e1d9ef42b533c9fb3fb14de2a4a3d66e30714015`: invalid Paystack signature, retry after transient verification failure, duplicate student webhook without entitlement extension, duplicate B2B refund replay, distinct same-amount refund events, and replay-safe campaign ledger behavior.
- [x] Server-side B2B rapid-click debounce browser assertion passed in the same run; raw, unique and billable click semantics are separately asserted in the advertiser report.
- [x] Current release-browser workflow passed: responsive phone/tablet checks, B2B browser-to-ledger journey, full disposable PostgreSQL QA, and online/offline generated-artifact browser journeys; screenshots uploaded and disposable services removed.
- [ ] B2B monetization is still IN_PROGRESS: backend does not independently verify the browser's 50%-visible/1,500 ms condition. Decide on stronger anti-abuse controls and document the client-trust limitation before claiming verified viewability.
- [ ] External-provider verification remains NOT_TESTED until test-only Paystack/SES/OpenAI/R2 configuration and safe provider-side evidence are available. Do not paste credentials into chat/repository; no live payments or billable GPU work without explicit approval.
- [ ] Run the final consolidated clean regression and finish the source-grounded documentation audit after external-provider verification is completed or explicitly dispositioned. Keep release BLOCKED and 400-user load test DEFERRED.


## Shop marketplace — implementation in progress (27 October 2026)

- [x] Product direction approved: campus classifieds, direct seller contact only, no buyer checkout or Prepza-held funds.
- [x] Home entry approved: five quick actions; replace Podcasts with Shop, keep Explore and bottom navigation unchanged.
- [~] Every product listing, including the first, costs KES 100 per 30-day period; manual per-item renewal is implemented and must be verified server-side through Paystack. No free-post allowance or automatic recurring charge.
- [~] Frontend and backend are both implemented: browse/search/detail, draft creation, optimized image upload, seller edit/pause/sold/remove, saved listings, WhatsApp/in-app chat, reporting and admin moderation. Verify the full journey and mobile/tablet visuals before marking complete.
- [~] Verify Paystack amount/currency mismatch quarantine, stale checkout retry, and audited admin payment reconciliation; a provider-successful mismatch must never be treated as paid automatically.
- [x] Prove the populated-database upgrade path through `20261029_shop_period_payment` in [PostgreSQL Backup Restore Rehearsal run 40712703724](https://github.com/apexstudying-cmd/prepza/actions/runs/40712703724); existing document data was preserved and Shop tables/payment columns were verified. The new shared-streak revision `20261030_shared_study_streak` extends the target head; its migration rehearsal is pending.
- [x] Pass the Shop buyer/seller/admin browser journeys and disposable PostgreSQL business-rule suite on exact PR #77 code head `3fcc2b3fbd9605c14c22a6b587475a779d559150`: Release Browser run [43024634046](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634046) verified buyer detail/save/Saved/report/contact, seller My Listings/pause/sold/paid-form disclosure, admin approve/reject/report/payment-review, and 99 PostgreSQL QA tests covering first/subsequent KES 100 periods, expiry/manual renewal, mocked Paystack verification/idempotency, ownership and moderation. This is pre-merge code-head evidence; PR #77 is now merged as `48a11afa5ca9b582d656cd83030f5dfefc87e22f`.
- [ ] Configure staging R2 test bucket/prefix and verify upload/read/delete with restricted credentials; do not use production objects for tests.
- [ ] Configure Paystack test-mode checkout/webhook evidence for the posting fee; never test live buyer payments because Shop does not process product purchases.
- [ ] Finish image lifecycle/retention rules, moderation support ownership, and product policy/privacy review.
- [x] Run and review Shop mobile/tablet visual checks for Prepza brand consistency. Exact-head screenshots at phone-small, phone-standard and tablet-portrait are in [artifact 13856133486](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634046/artifacts/13856133486); the review checked the Home/Shop navy-gold shell, underline tabs, white-card surfaces, 124px listing imagery, touch targets and bottom-navigation clearance. This is not a student usability study; provider/release certification remains open.
- [ ] Keep release blocked until the Shop gate is PASS or explicitly scoped out; source presence alone is not certification.

Cost notes: use the existing R2 helper/prefix, resize/re-encode images on upload, cap at six photos per listing and 5 MB per image, avoid a new paid image service, and measure shared account storage/operations before enabling broader listing traffic. Research and pricing assumptions, the direct-contact-only scope, the KES 100 per-item-per-30-day rule, legacy-draft safeguards and unresolved legal/provider checks are documented in `docs/architecture/shop.md`. R2's current published Standard free allowance is account-wide (10 GB-month, 1M Class A, 10M Class B); verify the current provider price page before launch.


Deployment note (27 October 2026): Render's `prepza` service has auto-deploy enabled for `main`. GitHub commits can enter the deployment queue without a manual deploy action; verify the Render deployment list before assuming a commit is only staged. External-provider and launch gates remain authoritative for release readiness.


## Shop UX and caching follow-up (27 October 2026)
- [x] Record the buyer, seller, moderator, renewal, payment-recovery, and cache behavior in [Shop User Flow](qa/SHOP_USER_FLOW.md); mocked-provider coverage and external-provider verification are distinguished explicitly.
- [x] Add researched screen-by-screen UX/UI and low-cost caching standard at `docs/ux/SHOP_UX_UI_STANDARD.md`.
- [x] Harden tab-memory Shop browse snapshots: public fields only (no viewer saved/is_mine flags or payment/moderation details), immediate same-query snapshot display while revalidating, stale warning/fallback on network failure, latest-request protection, and mutation invalidation. The Shop browse source contract is included in Frontend Build run [43024634109](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634109); the exact-head release browser [43024634046](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634046) passed.
- [x] Invalidate browse snapshots after listing edits, save/unsave, seller status actions, and admin moderation. Focused regression remains in `tests/test_shop_browse_cache_contract.py`; the release browser covers the role journeys and stale-cache mobile/tablet fallback. Exact-head Frontend Build [43024634109](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634109) and Release Browser [43024634046](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634046) passed. Provider-level R2 behavior remains unverified.
- [x] Shop image upload sets `Cache-Control: private, max-age=86400, immutable` through the existing R2 helper, and Shop presigned GET URLs last 24 hours to match that private cache window (previously 15 minutes). Contract coverage checks both settings. Frontend Build, Shop Marketplace Contract, phone/tablet browser coverage and Release Browser/Cross-System Regression passed on integrated code `3bc3b866`; the documentation-only follow-up commit `557daf93` also has green Frontend Build and focused runtime/security/student/admin/B2B/AI/Kokoro contract workflows. See [Shop contract run](https://github.com/apexstudying-cmd/prepza/actions/runs/40701583898), [release browser run](https://github.com/apexstudying-cmd/prepza/actions/runs/40701583921), and [latest Frontend Build](https://github.com/apexstudying-cmd/prepza/actions/runs/40701631502). Actual R2 response headers and browser-cache behavior remain unverified without safe staging credentials. No separate paid cache service was added.
- [ ] Run safe R2 staging upload/read/delete/head and verify actual Cache-Control plus presigned GET behavior; do not use production objects or fabricate provider evidence.

- [x] Shop commercial rule and mocked-provider enforcement: KES 100 buys 30 days per item, including the first; renewals are manual with no automatic charge. Exact-head release regression [43024634046](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634046) passed the 99-case PostgreSQL suite, including fee enforcement, expiry, manual renewal and callback idempotency. Real Paystack sandbox remains unverified; the populated-database migration rehearsal must still be repeated through Alembic head `20261030_shared_study_streak`.
- [~] Verify the populated-database migration/backup-restore through current Alembic head `20261030_shared_study_streak`. The prior rehearsal passed through `20261029_shop_period_payment` in run 40712703724; the latest PR #77 disposable migration and Shop expiry/renewal/callback tests passed, but the populated-database rehearsal has not yet been repeated for the newer head.
- [x] Research commercial seller pricing: retain KES 100/30 days for casual sellers initially; commercial shop subscription tiers are hypotheses only and must be validated before implementation. See `docs/architecture/shop.md`.


## 2026-10-31 — local Supabase migration rehearsal (in progress)

- [x] Preserve the pre-change local PostgreSQL backup and export the Supabase source as a custom-format archive; archive listing passed. Supabase remains read-only.
- [x] Restore the local backup into disposable database `prepza_migration_test_20261031`; restore succeeded and the clone contains 112 public tables.
- [x] Confirm the clone starts at Alembic revision `20261007_doc_material`; its Shop tables are missing and its two shared-streak tables already exist, matching the working local DB.
- [x] Diagnose stale running app container: it only contains migrations through `20261007_doc_material`; the rebuilt image contains all four later migrations and reports `20261030_shared_study_streak` as head.
- [x] Run `alembic upgrade head` from a one-off container created from the rebuilt image, with `DATABASE_URL` redirected to the disposable clone. The command returned successfully.
- [ ] Verify database-side Alembic revision is `20261030_shared_study_streak`, all expected Shop/streak tables and columns exist, constraints/indexes/FKs are correct, and pre-existing data remains intact. Do not count the command exit alone as migration PASS.
- [ ] If clone verification passes, compare Supabase source/destination definitions for selected application tables and build a strict data-only import allowlist with FK-safe order and sequence reset plan.
- [ ] Rehearse the selective import on a second disposable target before touching working local `prepza`.
- [ ] Verify imported row counts, orphan relationships, sequence next values, existing verified-account login and representative browser screens. Signup/SES delivery remains a separate concern.
- [ ] Keep Supabase read-only; never restore its full archive or managed schemas over the newer local schema.

Learning note: developers do not memorise every command. They learn tool concepts, inspect `--help`/runbooks/history, understand target selection and side effects, rehearse destructive operations on disposable environments, and verify outcomes. The detailed command explanations and exact migration rehearsal command are in `docs/engineering/LOCAL_SUPABASE_DATA_MIGRATION_WALKTHROUGH.md`.

- [x] Verify disposable-clone migration result: direct PostgreSQL query confirmed Alembic revision `20261030_shared_study_streak` and all three Shop tables plus both shared-streak tables exist. This is a partial rehearsal PASS; constraints, indexes, foreign keys and pre-existing data preservation still need inspection. Full evidence and commands: `docs/engineering/LOCAL_SUPABASE_DATA_MIGRATION_WALKTHROUGH.md`.


## 2026-11-05 — Login screen extraction verification (PR #65)

- [x] Extract the existing Login screen into `frontend/src/screens/auth/LoginScreen.tsx`; preserve the original component body, visual markup, local state, sign-in/resend endpoints, request payloads, Google OAuth URL, error handling, and existing navigation destinations. The only intended differences are the exported module boundary and narrower navigation callback type.
- [x] Verify the focused frontend module/source-transform contracts, offline Library regression, functional wiring/schema audits, TypeScript check, service-worker validation, and production build: [Frontend Build run 41241016697](https://github.com/apexstudying-cmd/prepza/actions/runs/41241016697) passed.
- [x] Verify the student-facing/Morio contracts: [Student Frontend Contract run 41241016700](https://github.com/apexstudying-cmd/prepza/actions/runs/41241016700) passed, including Morio identity/icon and student screen end-to-end contracts.
- [x] Verify the release browser/cross-system suite: [Release Browser/Cross-System Regression run 41241016614](https://github.com/apexstudying-cmd/prepza/actions/runs/41241016614) passed, including production image, disposable PostgreSQL/Redis, migrations and controlled SQL ledger, mobile/tablet browser checks, B2B browser-to-ledger regression, full disposable PostgreSQL QA, and online/offline generated-artifact journeys. The documentation-complete PR-head rerun [Release Browser/Cross-System Regression run 42000088464](https://github.com/apexstudying-cmd/prepza/actions/runs/42000088464) also passed on head `99583ad6ca22031031a86e069764d71609aed0dd`.
- [x] Confirm the PR-reported E2EE Security, Student Contract, Admin Route, B2B Contract, AI Economics, AI Generation Architecture, Study Navigation, and Prepza Control API workflows passed. StudyHub Library Flow was skipped by workflow conditions and is not counted as passing. PR #67 was squash-merged to main as 62cdf80f2652746593b58f131c939f95442b0446.
- [x] Integrate PR #65 into `main` after the documentation-complete Frontend Build, Student Frontend Contract, security, contract, and Release Browser/Cross-System Regression checks passed. Squash merge: `222b4011c40ddadaae3bdcf331022b79a78f5926`. The current work remains an incremental screen extraction, not completion of the repository-wide refactor.
- [ ] Continue the remaining frontend extractions and prebuild-transform retirement; then design backend app-factory/extensions boundaries and route/service extraction with contract tests.

Evidence is limited to the exact PR workflow runs linked above. These CI results do not certify live Paystack, SES, OpenAI, R2, or GPU provider behavior and do not clear unrelated release gates.


## 2026-11-05 — authentication flow extraction completed; chat options in verification

- [x] Extract the five remaining authentication-flow screens (ForgotPasswordScreen, ResetPasswordScreen, VerifyConfirmScreen, SignupScreen, and CheckEmailScreen) into frontend/src/screens/auth/AuthScreens.tsx in PR #66. The component bodies were compared against the previous main source and preserved byte-for-byte after normalizing only module exports and narrowed navigation callback types. The unique-username prebuild transform was updated to target the extracted Signup module while retaining its legacy fallback, with tests for both modes and idempotence.
- [x] PR #66 squash-merged to main as 29b582b6ca9e47b8a0cd725673c6be76b71358a1. Frontend Build run [42001807537](https://github.com/apexstudying-cmd/prepza/actions/runs/42001807537), Student Frontend Contract run [42001807515](https://github.com/apexstudying-cmd/prepza/actions/runs/42001807515), and Release Browser/Cross-System Regression run [42001807738](https://github.com/apexstudying-cmd/prepza/actions/runs/42001807738) passed on the exact PR head. The release run passed production image, disposable database/migration ledger, mobile/tablet browser checks, B2B browser-to-ledger, PostgreSQL QA, and online/offline generated-artifact journeys.
- [x] PR #67 extracts ChatOptionsScreen, moves shared chat data types into frontend/src/types/chat.ts, and extracts the existing shared Avi visual primitive into frontend/src/ui/Avi.tsx. The original 331-line screen body matches after only export/signature normalization and explicit injection of the existing file-extension helper and image-type list. Frontend Build (50 source/module tests, 5 offline Library tests, TypeScript, production build, and architecture audits), Student Frontend Contract, Student Contract, E2EE Security, E2EE Chat, B2B, AI economics/generation, Admin Route, Study Navigation, Prepza Control API, and full Release Browser/Cross-System Regression all passed on tested code head d19403803c3d8c851af2fbb6df5c8c8e6d73dcfc (runs 42003751611, 42003751434, 42003751659, 42003751463, 42003751612, 42003751503, 42003751473, 42003751575, 42003751456, 42003751472, 42003751592, and 42003751401). StudyHub Library Flow was skipped by workflow conditions and is not counted as passing.
- [x] Move the admin feature out of `App.tsx` into `frontend/src/admin/AdminPlatform.tsx`, `AdminSection.tsx`, `useAdminSectionController.ts`, `AdminSectionCoreViews.tsx`, `AdminSectionPlatformViews.tsx`, `AdminPanels.tsx`, `AdminGrowthPanels.tsx`, `AdminDomainPanels.tsx`, and `AdminShared.tsx`. Preserve admin section keys, route dispatch, server-side authorization, API calls, CSRF headers, state/loading behavior and panel actions. Add source-boundary tests and an admin ownership guide; merged to main in PR #77.
- [x] Complete the AdminSection view decomposition. `AdminSection.tsx` is now a 172-line dispatcher; `useAdminSectionController.ts` (934 lines) retains the existing state, effects, API/CSRF calls, and mutation handlers; `AdminSectionCoreViews.tsx` (783 lines) and `AdminSectionPlatformViews.tsx` (368 lines) contain typed render-only view modules. The hook is still called unconditionally so tab changes preserve state/effect lifetime.
- [~] `AdminPanels.tsx` remains 1,250 lines; its ambassador, opportunities, promotions, organisations, groups, universities and community panels are already separated from the main section, but could be split further by domain behind their own contracts.
- [ ] Continue frontend extraction with dependency mapping and contract tests. Remaining high-risk boundaries include ChatDetail/Chats (E2EE and realtime coupling), DocumentStudy/Reader (offline and progress contracts), and app navigation.
- [ ] Backend core extraction remains open: existing AI/document/retrieval/billing/storage/realtime modules already exist, and the Learning, Study, Document and Library model declarations now have feature-owned modules. The global Flask app and many route/service declarations remain in `app.py` (9,643 lines on main after merge `48a11afa`). The shared SQLAlchemy extension contract is complete; continue preserving legacy app/db/model import compatibility and defer app-factory conversion until import order allows it.


## 2026-11-05 — XP Progress extraction verified (PR #68)

- [x] Extract the active XPProgressScreen into frontend/src/screens/gamification/ProgressScreens.tsx; move XP response contracts to frontend/src/types/gamification.ts and the unchanged shared study-time formatter to frontend/src/lib/studyTime.ts. The original 141-line XP screen body and formatter were byte-for-byte compared with the previous main source after only export/signature normalization.
- [x] Preserve the xp-progress route and its existing pagination/API behavior. Route audit confirmed study-streak and time-studied currently render StudyActivityScreen; legacy inline declarations remain untouched and were not revived or deleted.
- [x] Frontend Build [run 42006708377](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708377) passed 53 source/module tests, 5 offline Library tests, functional wiring and ORM/schema audits, TypeScript, service-worker validation, and production build.
- [x] Student Frontend Contract [run 42006708434](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708434), Student Contract [run 42006708489](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708489), Admin Route Contract [run 42006708384](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708384), B2B Contract [run 42006708298](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708298), AI Economics [run 42006708562](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708562), AI Generation Architecture [run 42006708657](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708657), E2EE Security [run 42006708772](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708772), E2EE Chat [run 42006708473](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708473), Study Navigation [run 42006708393](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708393), and Prepza Control API [run 42006708504](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708504) passed.
- [x] Release Browser/Cross-System Regression [run 42006708497](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708497) passed production image build, disposable PostgreSQL/Redis and Alembic/SQL ledger, mobile/tablet browser checks, B2B browser-to-ledger regression, 98/98 PostgreSQL QA tests, online/offline Study Hub and generated-artifact journeys, screenshot upload, and service cleanup. StudyHub Library Flow [run 42006708366](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708366) was skipped by workflow conditions and is not counted as passing.
- [ ] Continue frontend extraction with dependency maps and behavior contracts. Remaining high-risk inline boundaries include ChatsScreen/ChatDetailScreen (E2EE and realtime), DocumentStudyScreen/DocumentReaderScreen (offline and progress), generation wrappers/flows, Home/Explore and app-shell navigation. PodcastPlayerScreen and AdminSection/admin panels are now extracted and merged to main in PR #77. Morio's tutor screen is module-owned; do not remap routes or rewrite UI as part of extraction.
- [x] Establish the shared SQLAlchemy extension boundary in PR #70 (`extensions.py`, explicit `init_extensions(app)`, and no constructor monkey-patch), preserving `from app import db`; the dedicated extension contract and full release regression passed.
- [x] Extract the public academic catalog endpoints (`GET /universities` and `GET /universities/<id>/programs`) into `academic_catalog_routes.py` in PR #73. The existing handler bodies and Flask endpoint names are preserved; focused route contract (5/5), release browser/cross-system regression, and related contract workflows passed. The tested source has 149 inline route decorators, 59 inline ORM models, and 156 total route registrations when the five notification and two academic-catalog module routes are included.
- [ ] Continue backend route/model extraction by bounded domain after mapping importers and dependencies. Keep `from app import app, db, Model` compatibility, Alembic metadata and registered endpoint contracts; defer app-factory conversion until import-time app dependencies are removed.


PR #68 was squash-merged to main as 74dcebce5dd05ad08b5e3d77007cc5205f0b7bc0 after all required PR-head checks passed. The merge contains the tested application-code head cc665bce25bb570abe659d33e675b5f8acba690a plus documentation-only commits; no application source changed after verification.


## 2026-11-05 — backend shared-extension boundary (PR #70; verified)

- [x] Establish the shared Flask-SQLAlchemy extension in `extensions.py`; preserve `from app import db` for existing modules, Alembic, and scripts.
- [x] Apply existing PostgreSQL pool defaults explicitly before `db.init_app(app)`; remove the `SQLAlchemy.__init__` monkey-patch from `db_runtime.py`.
- [x] Verify SQLite behavior, PostgreSQL pool option defaults/overrides, and extension initialization through focused contract tests and CI (6/6 passed; run 42010022947).
- [x] Run the full release browser/cross-system regression (run 42010022682 passed). No model, route, schema, or business logic extraction is included in this PR.


PR #70 was squash-merged to main as 907658079a63a61439b42ea7de33d46ca31d0658 after Backend Shared Extension Contract [42010022947] and Release Browser/Cross-System Regression [42010022682] passed on the application-code head. The dedicated contract passed all six tests. No separate post-merge workflow run is claimed.

## 2026-11-05 — Library and Notifications feature extraction (PR #69; merged)

PR #69 now groups the Library screen and Notifications feature boundaries in one reviewable change. The Library UI, response types, shared material-type helpers, and module-aware My Study transform are extracted. Notifications is moved end-to-end: its existing frontend screen and response type live in feature-owned files, and its five existing Flask handlers plus serializer live in `notification_routes.py`. The `notifications` UI route and backend registration point remain unchanged; app-shell empty/loading views and backend app/db/model/CSRF dependencies are passed explicitly. The existing notification preference helpers remain in app.py because other feature flows call them.

The backend route move preserves the original handler body, route function names, URL rules, methods, CSRF decorators, login/ownership checks, 24-hour announcement pin order, serialization fields, and response bodies. No schema, migrations, permission policy, UI redesign, or business rules changed. The branch was reconciled directly on current main after PR #70, preserving the shared SQLAlchemy extension boundary. Final application-code head `0f61c64793cc32befb8ea22ba8ffedf68ef12412` passed Frontend Build [42014965585] (69 source/module tests and 5 offline Library tests), Student Frontend [42014965317], Student Contract [42014965345], Admin Route [42014965329], E2EE Security [42014965431], E2EE Chat [42014965239], B2B [42014965382], AI Economics [42014965486], AI Generation [42014965230], Prepza Control API [42014965409], Study Navigation [42014965246], Study Hub Runtime [42014965289], and Backend Shared Extension Contract [42014965594]. Full Release Browser/Cross-System Regression [42014965433] passed production image, disposable DB/migrations/ledger, mobile/tablet, B2B ledger, 98/98 PostgreSQL QA, online/offline generated-artifact journeys, screenshot upload, and cleanup. StudyHub Library Flow [42014965411] was skipped by workflow conditions and is not counted as passing. PR #69 was squash-merged to main as `9a937eaca65f8995de5dc20cb3876577cc133445` after the final-head checks passed; no live third-party provider checks are implied.

## 2026-11-05 — Public academic catalog routes extracted (PR #73)

- [x] Add a focused backend route registrar for `GET /universities` and `GET /universities/<int:university_id>/programs`; keep the original endpoint names, GET methods, active-only filtering, alphabetical order, 404 behavior and JSON response shapes.
- [x] Confirm both original handlers are byte-for-byte identical after registrar indentation; no models, schema, migrations, permissions or signup logic moved.
- [x] Backend Academic Catalog Route Contract [run 42019950835](https://github.com/apexstudying-cmd/prepza/actions/runs/42019950835): py_compile and 5/5 focused tests passed.
- [x] Student Frontend [42019950427], Admin Route [42019950566], B2B [42019950492], E2EE Security [42019950395], Study Navigation [42019950431], Prepza Control API [42019950757], AI Economics [42019950545], and Kokoro syntax [42019950385] passed.
- [x] Release Browser/Cross-System Regression [run 42019950561](https://github.com/apexstudying-cmd/prepza/actions/runs/42019950561) passed production image, disposable PostgreSQL/Redis, Alembic/SQL ledger, app startup, responsive mobile/tablet, B2B ledger regression, 98/98 PostgreSQL QA, online/offline generated-artifact journeys, screenshot upload, and service cleanup.
- [x] Extract the University and Program ORM models into academic_models.py in PR #74, retaining the same shared SQLAlchemy metadata and legacy `from app import University, Program` exports. The exact original class block is byte-for-byte identical; 4 new model tests plus 6 extension tests passed (10/10), along with the full release regression.
- [ ] Continue backend model and route extraction in dependency-mapped domain slices. Current tested source retains 57 inline ORM model classes and 149 inline Flask route decorators; two academic models, five notification routes, and two academic catalog routes now live in feature modules. No app factory exists yet.

PR #73 was squash-merged to `main` as `d57cfecde2c98b59eec867c70cca4270ed2b1e73` after Backend Academic Catalog Route Contract [42019950835], related student/admin/B2B/E2EE/AI/navigation/control workflows, and Release Browser/Cross-System Regression [42019950561] passed. No model or schema extraction was included.

## 2026-11-05 — Academic catalog model extraction (PR #74)

- [x] Move the existing `University` and `Program` class declarations into `academic_models.py` using the shared `extensions.db` object. Keep the import at the original point after `User` and before `ContentItem`.
- [x] Preserve legacy `from app import University, Program` compatibility and the exact table names, columns, lengths, nullability, uniqueness, defaults and foreign-key target. The original model block was byte-for-byte compared after relocation.
- [x] Backend Shared Extension Contract [42021795293](https://github.com/apexstudying-cmd/prepza/actions/runs/42021795293): Python compilation and 10/10 tests passed (6 existing extension tests + 4 model mapping/compatibility tests).
- [x] Student Frontend [42021795416], Student Contract [42021795394], Admin Route [42021795332], B2B [42021795333], E2EE Security [42021795546], E2EE Chat [42021795286], Study Navigation [42021795308], Prepza Control API [42021795303], AI Economics [42021795374], AI Generation Architecture [42021795427], and Kokoro syntax [42021795321] passed.
- [x] Release Browser/Cross-System Regression [42021795474](https://github.com/apexstudying-cmd/prepza/actions/runs/42021795474) passed production image, PostgreSQL/Redis, Alembic migrations/ledger, app startup, responsive browser checks, B2B ledger regression, 98/98 PostgreSQL QA, online/offline generated-artifact journeys, screenshot upload and cleanup. StudyHub Library Flow [42021795345](https://github.com/apexstudying-cmd/prepza/actions/runs/42021795345) was skipped by workflow conditions.
- [ ] Continue bounded model extraction only after reviewing foreign-key consumers, relationships, Alembic metadata, and import compatibility. The current tested source has 57 inline ORM classes plus 2 academic models in academic_models.py; app.py remains a global Flask entry point.

PR #74 was squash-merged to `main` as `6b82aba7bd7d167488c4a0e9921be6deb50a7648` after the 10/10 Backend Shared Extension Contract and full Release Browser/Cross-System Regression [42021795474] passed. Current backend snapshot: 10,174 lines in app.py, 57 inline model declarations, two academic models in academic_models.py, 149 inline route decorators, and 156 total route registrations across the app and route modules.


## 2026-11-05 — Morio AI Tutor screen extraction (PR #75; verified)

- [x] Move the existing AITutorScreen into `frontend/src/screens/tutor/AITutorScreen.tsx`; keep TutorMsg, PickableDoc, and the existing document-keyed AI_TUTOR_CACHE module-scoped with the screen.
- [x] Preserve the `ai-tutor` route, document picker, GET/POST tutor endpoints, CSRF headers and request body, 20-second `tutor_chat` heartbeat, 429/503 error messages, and existing navigation destinations. Inject GenerationError, DelayedScreenSkeleton, and SkeletonAITutor from the app shell as typed props.
- [x] Compare the original 183-line component body against the prior main source; it is byte-for-byte identical after export/signature normalization and the explicit shell-component prop injection.
- [x] Frontend Build [42022943650](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943650), Student Frontend Contract [42022943640](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943640), Student Contract [42022943669](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943669), E2EE Security [42022943817](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943817), E2EE Chat [42022943967](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943967), AI Economics [42022943628](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943628), AI Generation [42022943687](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943687), B2B [42022943975](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943975), Admin Route [42022943910](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943910), Study Navigation [42022943704](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943704), and Prepza Control API [42022943818](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943818): passed.
- [x] Release Browser/Cross-System Regression [42022943630](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943630) passed production image, disposable PostgreSQL/Redis, Alembic migrations/ledger, app startup, mobile/tablet browser checks, B2B browser-to-ledger regression, 98/98 PostgreSQL QA, online/offline and generated-artifact browser journeys, screenshots, and cleanup.
- [ ] Continue with the high-risk ChatDetail/Chats, DocumentStudy/Reader, generation-flow, Home/Explore and app-navigation boundaries only after dependency mapping and dedicated behavior contracts. AdminSection is already extracted; further controller decomposition must protect its unconditional hook lifecycle, permissions, API and CSRF contracts.

StudyHub Library Flow [42022943808](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943808) was skipped by workflow conditions and is not counted as passing. The tested application-code head was `f5f8afb34a8d74c742de4b4d33762ec882b05a81`; subsequent PR commits updated documentation only.


## 2026-11-05 — Splash and Edit Profile extraction (PR #77; verification in progress)

- [x] Extract the existing SplashScreen to frontend/src/screens/onboarding/SplashScreen.tsx and EditProfileScreen to frontend/src/screens/profile/EditProfileScreen.tsx in the same consolidated PR. App.tsx is reduced from 11,853 to 11,591 lines on the PR branch (262 fewer lines).
- [x] Compare both component bodies directly against the base main source. Both are byte-for-byte identical after normalising only module exports, the explicit brandline prop, narrowed navigation callback types, and the extracted local EditProfileMe response type.
- [x] Preserve Splash session restoration: 2.2-second display timing, /me request, full academic-profile check, confirmed-401 login routing, one retry for other failures, manual retry UI, and canonical /icon-192.png asset.
- [x] Preserve Edit Profile behavior: /me, university/program loading, profile PATCH, academic-context event, image processing to 512×512 WebP at quality 0.82, 512 KB size limit, signed upload and confirmation endpoints, CSRF headers, offline avatar cache writes/removal, and return-to-profile navigation.
- [x] Update apply_study_navigation_polish.py to handle the module-owned SplashScreen and pass offline resume behavior from the app shell. The transform now re-runs idempotently even when its historical marker already exists; it no longer silently skips the module patch. Update the production-build verifier and workflow anchors to check the new module boundary.
- [x] Frontend Build [run 42030603950](https://github.com/apexstudying-cmd/prepza/actions/runs/42030603950) passed 76 source/module contract tests, 5 offline Library regression tests, TypeScript, service-worker validation, production build, and architecture audits.
- [x] Student Frontend [42030604065], Student Contract [42030603908], Admin Route [42030604002], B2B [42030603900], AI Generation [42030604051], AI Economics [42030604139], Prepza Control API [42030603917], E2EE Security [42030603959], and E2EE Chat [42030604078] passed on the tested code head.
- [x] Full Release Browser/Cross-System Regression [run 42030603969](https://github.com/apexstudying-cmd/prepza/actions/runs/42030603969) passed on the application-code head: production image, disposable PostgreSQL/Redis, all 43 migration files and controlled SQL ledger, app startup, mobile/tablet responsive browser checks, B2B browser-to-ledger metering, 98/98 PostgreSQL QA tests, online/offline Study Hub and generated-artifact browser journeys, screenshots, and service cleanup. The later PR commits are documentation-only.
- [ ] Continue with the high-risk ChatDetail/Chats, DocumentStudy/Reader, generation flows, Home/Explore and app-shell boundaries only after dependency mapping and dedicated behavior contracts. Podcast Player and Admin feature panels are extracted and merged to main in PR #77. Backend extraction remains a separate staged effort.

PR #77 was intentionally one consolidated review rather than separate PRs for each screen; it was squash-merged to main as `48a11afa5ca9b582d656cd83030f5dfefc87e22f` after exact-head checks passed. The frontend refactor remains incomplete.


## 2026-11-05 follow-up — New Chat extraction (PR #77)

- [x] Extract NewChatScreen to frontend/src/screens/chat/NewChatScreen.tsx (159 lines). App.tsx is now 11,440 lines on the PR branch, 413 lines fewer than the 11,853-line starting point.
- [x] Directly compare the moved NewChatScreen body with base main; the body is byte-for-byte identical after normalising only the module export and narrowed callback type.
- [x] Add source contracts for debounced student search, cancellation/timeout cleanup, direct chat create/reuse, group validation/creation, CSRF headers, selected participant handling, and chat-detail navigation.
- [x] Latest Frontend Build [42031983870] passed 78 source/module contract tests, 5 offline Library regression tests, TypeScript, service-worker validation, production build, and architecture audits. Student Frontend [42031983952], Student Contract [42031983901], Admin Route [42031984066], B2B [42031983984], AI Economics [42031983713], AI Generation [42031983800], Prepza Control API [42031983813], E2EE Chat [42031983969], and E2EE Security [42031983859] passed.
- [x] Full Release Browser/Cross-System Regression [42031984075](https://github.com/apexstudying-cmd/prepza/actions/runs/42031984075) passed on the New Chat code head: production image, disposable PostgreSQL/Redis, 43 migration files and controlled ledger, app startup, mobile/tablet browser checks, B2B browser-to-ledger metering, 98/98 PostgreSQL QA, online/offline Study Hub and generated-artifact journeys, screenshot upload, and cleanup. The commits after this tested application-code head are documentation-only.


## 2026-11-05 follow-up — Time Studied and Share Opportunity extractions (PR #77)

- [x] Extract TimeStudiedScreen into frontend/src/screens/gamification/TimeStudiedScreen.tsx (61 lines); App.tsx reduced by 54 lines.
- [x] Extract ShareOppForm into frontend/src/screens/opportunities/ShareOppForm.tsx (45 lines); App.tsx reduced by 40 lines.
- [x] Directly compare both moved component bodies against base main: both are byte-for-byte identical after normalising only module exports and narrowed navigation callback types.
- [x] Add focused source contracts for study period selection, /study-time loading/cancellation, duration formatting, and profile navigation; add form field, category, controlled description, and existing navigation contracts.
- [ ] Latest Frontend Build [42034151911](https://github.com/apexstudying-cmd/prepza/actions/runs/42034151911) and full Release Browser/Cross-System Regression [42034151448](https://github.com/apexstudying-cmd/prepza/actions/runs/42034151448) are running on the latest code head. Do not mark these two extractions release-verified until the latest checks pass.


## 2026-11-05 follow-up — Student Profile extraction (PR #77)

- [x] Extract StudentProfileScreen and its PublicProfile/FollowSummary response types to frontend/src/screens/profile/StudentProfileScreen.tsx (164 lines). App.tsx is now 11,286 lines on the PR branch, 567 fewer than the original 11,853-line baseline.
- [x] Compare the moved component body directly with base main. It is byte-for-byte identical after normalising only the module export and narrowed callback/back-screen types. The App back-screen state is narrowed to its two actual values ('chat-detail' and 'chats'); runtime behavior is unchanged.
- [x] Protect public-profile/follow-summary fetches, private-profile handling, follow/unfollow and pending states, direct-message creation, chat-options navigation, and XP/follower/document/study-time statistics with module contracts.
- [x] Frontend Build [42033518073] passed 80 source/module contract tests, 5 offline Library tests, TypeScript, service-worker validation, production build and architecture audits. Student Frontend, Student Contract, Admin Route, B2B, AI economics, AI generation, Prepza Control API, and E2EE Chat passed on the tested code head.
- [x] Full Release Browser/Cross-System Regression [42033518119](https://github.com/apexstudying-cmd/prepza/actions/runs/42033518119) passed on the Student Profile code head: production image, PostgreSQL/Redis, 43 migration files and controlled ledger, app startup, mobile/tablet browser checks, B2B metering, 98/98 PostgreSQL QA, online/offline Study Hub and generated-artifact journeys, screenshots, and cleanup.
- [ ] E2EE Security Regression [42033518226](https://github.com/apexstudying-cmd/prepza/actions/runs/42033518226) is still running at the checkout step; wait for its result before merge. Subsequent PR commits are documentation-only.


## 2026-11-05 follow-up — Study Streak extraction (PR #77)

- [x] Extract StudyStreakScreen and its local streak response types into frontend/src/screens/gamification/StudyStreakScreen.tsx (214 lines); App.tsx reduced by 205 lines.
- [x] Compare the moved component body with base main; it is byte-for-byte identical after normalising only the module export and navigation callback type.
- [x] Add contracts for month-scoped /streak loading, cancellation, selected-day interaction, month navigation, milestones, duration formatting, and profile/share-sheet navigation.
- [x] The first typecheck identified the existing share-sheet navigation in TimeStudiedScreen; the module callback type and regression contract now include both profile and share-sheet routes. No UI or runtime logic was changed for this correction.
- [x] Frontend Build [42034876037](https://github.com/apexstudying-cmd/prepza/actions/runs/42034876037) passed on the Study Streak code head: 86 frontend source/module contract tests, 5 offline Library regression tests, TypeScript, service-worker validation, production Vite build, architecture audits, and launch-wiring verification.
- [ ] Full Release Browser/Cross-System Regression [42034875673](https://github.com/apexstudying-cmd/prepza/actions/runs/42034875673) remains queued/in progress on the same application-code head; do not mark the latest code head fully release-verified until it succeeds.


## 2026-11-05 follow-up — Profile screen extraction (PR #77)

- [x] Extract ProfileScreen into frontend/src/screens/profile/ProfileScreen.tsx (179 lines) and move its screen-owned PROFILE_CACHE with it.
- [x] Move shared ProfileMe and HomeDocument contracts to frontend/src/types/profile.ts and GamificationSummary to frontend/src/types/gamification.ts; App.tsx imports those shared types.
- [x] Keep the existing SkeletonProfile implementation in App.tsx and inject it as a component prop; route dispatch and app-level state ownership remain centralized.
- [x] Directly compare the moved ProfileScreen component body with base main; it is byte-for-byte identical after normalising only the module export, explicit SkeletonProfile prop, and narrowed route callback type.
- [x] Add source contracts for profile data requests, cached state, saved/activity/material tabs, cancellation, university/program loading, follow requests, achievements, and existing navigation destinations.
- [x] Frontend Build [42036291254](https://github.com/apexstudying-cmd/prepza/actions/runs/42036291254) passed on the ProfileScreen code head: 88 frontend source/module contract tests, 5 offline Library regression tests, TypeScript, service-worker validation, production build, architecture audits and launch-wiring verification.
- [ ] Full Release Browser/Cross-System Regression [42036291297](https://github.com/apexstudying-cmd/prepza/actions/runs/42036291297) and the remaining contract/security workflows are queued on the ProfileScreen code head. Await these before merge or declaring full release verification.


## 2026-11-05 follow-up — Document Ready extraction (PR #77)

- [x] Extract DocReadyScreen into frontend/src/screens/study/DocReadyScreen.tsx (73 lines); App.tsx reduced by 69 lines.
- [x] Move the shared DocumentDetail contract into frontend/src/types/documents.ts and import it from App.tsx and DocReadyScreen.
- [x] Preserve the DocReadyScreen body byte-for-byte against base main after normalising only the module export, injected TopBar component, and local DocReadyRoute type replacing the App-local Screen alias.
- [x] Add source contracts for document detail loading/error handling, metadata labels, all seven existing action destinations, and the existing header.
- [x] Frontend Build [42036938429](https://github.com/apexstudying-cmd/prepza/actions/runs/42036938429) passed on code head 74b8fac: 90 frontend source/module contract tests, 5 offline Library tests, TypeScript, service-worker validation, production build, architecture audits and launch-wiring verification.
- [ ] Full Release Browser/Cross-System Regression [42036938563](https://github.com/apexstudying-cmd/prepza/actions/runs/42036938563) and remaining contract/security workflows are queued on this code head; wait for all before merge.


## 2026-11-09 — Consolidated frontend and public-shell extraction (PR #77; historical pre-verification snapshot)

The active integration branch now also carries the public application-shell route extraction that had been developed separately in PR #76. The root document (`/`), root-scoped service worker (`/sw.js`), and process-health (`/health`) handlers are registered through `public_shell_routes.py`; `app.py` injects the existing Flask app, shared database extension, limiter, and safe opportunity-expiry callback. Route paths, endpoint names, methods, service-worker content/cache headers, health SQL probe, limiter exemption, sweep side effect, and response bodies are protected by focused Flask test-client contracts. No app factory, ORM model, middleware, schema, or migration change is included.

The public-shell code and contract tests are consolidated into PR #77. This paragraph records the state before final CI completed; it is superseded by the exact-head verification closeout below. PR #76 was closed as superseded after its source, tests, and workflow were integrated into PR #77; PR #76 was not merged.

The frontend extraction remains incremental: continue mapping high-coupling screens and app-shell ownership before moving them. Preserve existing component bodies, route dispatch, parent-owned state, API contracts, and behavior; do not redesign or rewrite screens.

## 2026-11-09 — Consolidated refactor verification closeout

Verified against the exact PR #77 head `b37cad55f3fb6e389dead1d4ca19df2f31265674` (base `main` at `459c96cd7179810499edbec266e1f5deab3f9d4c`). PR #77 contains 30 changed files (+2,191/−1,236 lines) and remains open, unmerged, and mergeable. On this exact head, 16 GitHub Actions workflows passed: Frontend Build; Study Navigation Polish; Student Frontend Contract; Student Contract Validation; Admin Route Contract; Prepza Control API; Backend Shared Extension Contract; Backend Academic Catalog Route Contract; B2B Contract Validation; AI Generation Architecture; AI Economics Validation; E2EE Chat Validation; E2EE Security Regression; Study Hub Runtime Regression; Kokoro GPU Worker Validation; and Release Browser and Cross-System Regression. (The workflow inventory contains 16 successful runs plus one skipped run.)

Release Browser and Cross-System Regression [run 42581515451](https://github.com/apexstudying-cmd/prepza/actions/runs/42581515451) passed on this exact SHA: production image build; disposable PostgreSQL/Redis startup; Alembic migrations and controlled migration-ledger checks; app startup; mobile/tablet responsive browser checks; B2B browser-to-ledger metering regression; full disposable PostgreSQL QA; online/offline and generated-artifact browser journeys; responsive screenshot upload; and service cleanup. The separate StudyHub Library Flow [run 42581515401](https://github.com/apexstudying-cmd/prepza/actions/runs/42581515401) was skipped by workflow conditions and is not counted as a pass. The failure-log collection step was skipped because the job succeeded.

At this exact PR head, `frontend/src/App.tsx` is 10,745 lines and `app.py` is 10,139 lines. This is a structural refactor, not completion of all repository modularization: both root files remain substantial and further bounded extraction can continue later. No production deployment, live provider verification, or production-database migration is implied by these CI results.

PR #77 remains open and unmerged. These checks verify the integration branch only; `main` does not contain these changes until the PR is merged. Do not merge without the user's explicit approval.

## 2026-11-09 — Admin feature extraction and Shop UX follow-up

- [x] Admin feature extraction verified on PR #77 code head `49e2782b911e154fc649f50d4d0356944fe72d1c`. `App.tsx` fell from 8,903 to 5,323 lines (3,580 lines / 40.2%) by moving the existing admin implementation into four feature-owned modules; this is a structural move, not a claim that total repository LOC fell by that amount. Frontend Build, source-transform/admin contracts, TypeScript, production frontend build, Student Frontend Contract, Prepza Control API, E2EE, B2B, AI, navigation, Admin Route and full Release Browser/Cross-System Regression all passed on that exact code head. StudyHub Library Flow was skipped by workflow conditions and is not counted as a pass.
- [x] Complete the AdminSection controller/view split: `AdminSection.tsx` is a 172-line dispatcher; `useAdminSectionController.ts` (934 lines) retains the original state/effects/API/CSRF/mutation logic; `AdminSectionCoreViews.tsx` (783 lines) and `AdminSectionPlatformViews.tsx` (368 lines) contain typed render-only views. The hook remains unconditional to preserve tab-switch state/effect lifetime. Frontend Build and full Release Browser/Cross-System Regression passed on code head `82b792a64aeec6af70e38e508c44afca33666c1e` (runs 42599433294 and 42599433357).
- [~] Shop UX remediation is underway in `frontend/src/shop/ShopScreen.tsx`: listing cards are semantic keyboard-operable buttons; Shop section navigation announces its current page; primary/back/navigation actions meet 44px touch guidance; active filters have a one-tap clear action; filtered-empty results have a distinct recovery message; first-load browse uses reserved-space skeletons; the header uses Prepza navy/gold; listing create/edit now uses native required-field validation and one submit path. Screenshot review found single-result grids left the only card narrow, now fixed with `auto-fit`; phone-small screenshots also exposed the fixed global bottom nav covering lower content, now addressed with safe-area-aware bottom padding and a browser assertion that the listing submit action scrolls above the nav.
- [~] Shop phone/tablet responsive screenshots are now captured on PR #77 head `949530b` (artifact 13845874778 in run 43001889849), and the responsive browser checks plus full disposable PostgreSQL QA passed. Screenshot review still finds a visual-language gap against Home: Shop has a comparatively tall standalone navy header/subnav, denser small typography and oversized listing image/card treatment. The screenshot suite verifies rendering/viewport behavior, not visual consistency or usability quality. Continue with a focused visual-system pass and explicit buyer/seller/admin browser journeys (detail, create/payment, My Listings, Saved, seller contact, reporting, moderation); keep Shop release gate IN_PROGRESS.


## 2026-11-09 — Admin view split exact-head verification correction

The AdminSection controller/view split is verified on application-code commit `82b792a64aeec6af70e38e508c44afca33666c1e`. Frontend Build [run 42599433294](https://github.com/apexstudying-cmd/prepza/actions/runs/42599433294) passed, including TypeScript and the production frontend build. Release Browser and Cross-System Regression [run 42599433357](https://github.com/apexstudying-cmd/prepza/actions/runs/42599433357) also passed. Across this exact code head, 16 GitHub Actions workflows succeeded and StudyHub Library Flow was skipped by workflow conditions; the skipped workflow is not counted as a pass. The release-browser job completed production image build, disposable PostgreSQL/Redis and migration-ledger checks, app startup, phone/tablet responsive journeys, B2B browser-to-ledger checks, full disposable PostgreSQL QA, online/offline generated-artifact journeys, screenshot upload and cleanup.

The current PR #77 head is `7d6fa6545c8c4bb666a7690e62752eee8ca209e1`. The ten commits after the verified application-code head contain the Admin view type-only import fix (included in the verified `82b792a` head), documentation updates, and a comment-only clarification to the Frontend Build workflow; they do not change application runtime behavior. PR #77 remains open and unmerged. These results verify the refactor branch, not a production release or live provider behavior.


## 2026-11-11 — Admin domain panels decomposed (PR #77)

- [x] Split the independent admin domain panels without rewriting their component bodies: `AdminGrowthPanels.tsx` (531 lines: ambassadors/opportunities), `AdminDomainPanels.tsx` (728 lines: promotions/organisations/groups/universities/community), and `AdminPanels.tsx` as a three-line compatibility barrel. Existing `AdminSection.tsx` imports remain unchanged.
- [x] Add `tests/test_admin_domain_panels_boundaries.py` and update the legacy Admin ownership contract to assert the new module boundary and preserve all existing section keys.
- [x] Frontend Build [run 43001624586](https://github.com/apexstudying-cmd/prepza/actions/runs/43001624586) passed on exact code head `99796c39e81f2ed79949e9b492b31a5541de5d8b`: 120 source/transform tests, 5 offline Library tests, functional-wiring and ORM/schema audits, TypeScript, service-worker validation and production Vite build.
- [x] Full Release Browser/Cross-System Regression passed on exact PR #77 head `949530b97fea9df8557eddbd408f2c667130c511` (run 43001889849); Frontend Build passed on the same head (run 43001890115). 16 workflows succeeded; StudyHub Library Flow was skipped and is not counted as a pass. PR #77 remains open and unmerged.

Next: continue only with another independent, low-coupling boundary after the exact-head checks finish. Keep the Admin controller's state/effect lifecycle intact; do not rewrite Admin workflows or change routes/API contracts.


## 2026-11-11 — Exact-head release regression and Shop screenshot review

Release Browser and Cross-System Regression [run 43001889849](https://github.com/apexstudying-cmd/prepza/actions/runs/43001889849) passed on exact PR #77 head `949530b97fea9df8557eddbd408f2c667130c511`. The job built the production image; started disposable PostgreSQL/Redis; passed Alembic and controlled migration-ledger checks; passed phone-small (360x800), phone-standard (390x844), and tablet-portrait (768x1024) browser checks; passed B2B browser-to-ledger metering; passed the full disposable PostgreSQL QA suite; passed online/offline Study Hub and generated-artifact journeys; uploaded 12 responsive screenshots (artifact [prepza-mobile-responsive-screenshots](https://github.com/apexstudying-cmd/prepza/actions/runs/43001889849/artifacts/13845874778)); and cleaned up disposable services/volumes. Frontend Build [run 43001890115](https://github.com/apexstudying-cmd/prepza/actions/runs/43001890115) also passed on the same exact head. Of 17 workflows on the head, 16 succeeded and StudyHub Library Flow was skipped by workflow conditions; the skipped workflow is not counted as a pass. This verifies the PR branch, not production deployment or live provider behavior.

Shop responsive screenshots were inspected at phone-small, phone-standard and tablet-portrait. The layouts render without the browser gate failing, but Shop still presents a more standalone shell than Home (tall navy header and section pills, smaller/dense copy, and large product-card imagery). This is recorded as an outstanding visual-consistency task, not a passed design audit. The dedicated Shop detail/Saved/My Listings/seller-contact/report/moderation journeys and live Paystack/R2 provider checks remain separate follow-ups. No merge or deployment was performed.


## 2026-11-11 — Podcast Player and Shop journey closeout (PR #77)

- [x] Extract Podcast Player into `frontend/src/screens/podcast/PodcastPlayerScreen.tsx` (349 lines) with explicit app-owned props/callbacks. The App composition root is now 5,034 lines; `app.py` remains 9,643 lines. No route, API, billing, activity-credit or playback business-rule rewrite was intended.
- [x] Fix the offline cached-descriptor edge case: a service worker can return a cached `ready` status whose `audio_url` is still remote. The player now resolves the account-scoped local audio Blob before trusting a network URL when offline.
- [x] Verify podcast lifecycle and offline replay on exact PR #77 head `76a435d91db27ca09292e20d16c31ec2b34c9884`: podcast activity credit continues while playback is hidden; pausing stops credit; all 12 canonical generated-material GETs are privately owned and cached; no generation POST occurs during offline replay; cached podcast descriptor and actual Blob open offline and survive reload.
- [x] Apply the Shop visual consistency pass: compact underline tabs replace standalone pills, card image treatment is reduced to a 124px listing-card image/placeholder, title/price/meta hierarchy is closer to Home's typography, and existing 44px targets, navy/gold palette, routes and fee rules are preserved.
- [x] Add `scripts/test_browser_shop_journeys.py` to the release workflow. Browser checks cover buyer browse/detail/save and Saved screen/report/in-app chat/WhatsApp; seller My Listings, pause, mark sold and the KES 100 paid listing form; admin approve/reject, report resolution and payment-review notes/allow-retry. The admin approval fixture includes a synthetic uploaded-photo object key to exercise the approval rule; this is not live R2 evidence.
- [x] Frontend Build [run 43023202179](https://github.com/apexstudying-cmd/prepza/actions/runs/43023202179) passed. Release Browser and Cross-System Regression [run 43023202418](https://github.com/apexstudying-cmd/prepza/actions/runs/43023202418) passed on the exact code head above: production image, disposable PostgreSQL/Redis, Alembic/controlled ledger, phone/tablet responsive browser, Shop buyer/seller/admin browser journeys, B2B browser-to-ledger, 99 disposable PostgreSQL QA tests, online/offline Study Hub and generated-artifact journeys, screenshot upload and disposable-service cleanup. The screenshot artifact is [prepza-mobile-responsive-screenshots, artifact 13855748767](https://github.com/apexstudying-cmd/prepza/actions/runs/43023202418/artifacts/13855748767).
- [x] Of 17 workflows on this exact PR head, 16 succeeded; StudyHub Library Flow was skipped by its workflow condition and is not counted as a pass.
- [ ] Keep PR #77 open and unmerged until the user reviews/approves it. Live Paystack sandbox checkout/webhook and real R2 object/header operations remain unverified. Shop remains IN_PROGRESS in the release ledger; the overall release remains BLOCKED. No deployment or production migration was performed.


## 2026-11-12 — consolidated refactor merged; Shop role journeys verified

- [x] Merge the single consolidated architecture integration PR #77 to main as [48a11afa5ca9b582d656cd83030f5dfefc87e22f](https://github.com/apexstudying-cmd/prepza/commit/48a11afa5ca9b582d656cd83030f5dfefc87e22f) after exact-head checks passed on 3fcc2b3fbd9605c14c22a6b587475a779d559150. No additional slice PRs were created.
- [x] Verify the final PR code head: Frontend Build [43024634109](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634109) passed 124 source/transform contracts, 5 offline Library tests, functional/schema audits, TypeScript, service-worker validation and production Vite build. Release Browser [43024634046](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634046) passed production image, disposable PostgreSQL/Redis, Alembic/SQL ledger, phone/tablet, Shop buyer/seller/admin journeys, B2B, 99 PostgreSQL QA tests, online/offline artifact replay, screenshots and cleanup. Sixteen of 17 workflows succeeded; StudyHub Library Flow was skipped.
- [x] Review 16 screenshots in [artifact 13856133486](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634046/artifacts/13856133486). Shop's browse, Saved, seller and admin surfaces now use the Prepza navy/gold and white-card hierarchy; the review is visual QA, not a student usability study.
- [x] Confirm current main source sizes after merge: frontend/src/App.tsx 5,034 lines; app.py 9,643 lines. Admin boundaries: AdminSection.tsx 172; useAdminSectionController.ts 934; core/platform views 783/368; growth/domain panels 531/728; AdminPanels.tsx remains a compatibility barrel. Podcast Player is a 349-line feature module.
- [~] Continue only with bounded, behavior-preserving frontend boundaries. The current route map shows `document-reader` and `chat-detail` are active inline screens; `ChatsScreen` and `DocumentStudyScreen` are legacy declarations not mounted by the current route switch (`chats` uses `WhatsAppChatExperience`, and `document-study` uses `DocumentStudyHubScreen`). AdminSection/Admin panels and Podcast Player are already module-owned. Next: make the active DocumentReader transform chain module-aware before moving it, then map ChatDetail's E2EE/realtime dependencies. Backend app.py remains large; further model/route/service extraction needs import-order and compatibility contracts.
- [x] Re-run populated-database upgrade and backup/restore through current Alembic head `20261030_shared_study_streak`: PostgreSQL Backup Restore Rehearsal [run 43171200015](https://github.com/apexstudying-cmd/prepza/actions/runs/43171200015) passed both the existing-database document/material preservation job and the PostgreSQL 17 custom-format backup/restore job on code commit `73276018786bdaf007396c514fa0f358145138a7`. The final combined clean regression still needs one exact SHA.
- [ ] Verify real Paystack sandbox checkout/webhooks and R2 upload/read/head/delete plus actual response headers using safe staging credentials. Do not run live payments or provision paid services.
- [ ] Complete staging page-text/observability migrations and native-text-only index backfill; perform human review of representative-course retrieval/citation faithfulness.
- [ ] Verify Sentry notification delivery and browser/provider request-ID propagation. Keep release BLOCKED until all release-scoped gates are closed or explicitly dispositioned.

## 2026-11-12 — current-main CI and populated-database rehearsal reconciliation

Current main is documentation-only commit `09bd1d82910d83797da2303a9f42afbd1739fbfe`; the latest verified runtime code head is `0f393bd011d6047915cbb12a15acac87f21102c0`. No open PRs were found. All 12 push-triggered workflows on 09bd1d completed successfully; the preceding runtime head 0f393 had 13 successful push-triggered workflows, including the full Release Browser. Frontend Build [43171345722](https://github.com/apexstudying-cmd/prepza/actions/runs/43171345722) passed 124 frontend/source-transform contracts, 5 offline Library tests, functional/schema audits, TypeScript, service-worker validation and production Vite build. Release Browser [43171345717](https://github.com/apexstudying-cmd/prepza/actions/runs/43171345717) passed production image, disposable PostgreSQL/Redis, Alembic and controlled SQL ledger, phone/tablet, Shop buyer/seller/admin journeys, B2B browser-to-ledger, 99 PostgreSQL QA tests, online/offline Study Hub and generated-artifact journeys, screenshot upload and cleanup. Release QA Trace [43171345768](https://github.com/apexstudying-cmd/prepza/actions/runs/43171345768) passed all 11 feature traces with zero failures/warnings after the manifest was updated to point to the extracted study-model modules.

The populated-database upgrade and backup/restore gate is now **PASS** on commit `73276018786bdaf007396c514fa0f358145138a7` in [run 43171200015](https://github.com/apexstudying-cmd/prepza/actions/runs/43171200015). The migration seeded an existing document and generated material at prior revision `20261005_chat_attach_source_doc`, upgraded to `20261030_shared_study_streak`, and verified document/material preservation, the nullable material FK, Shop payment-review schema and shared-streak tables. The custom-format PostgreSQL 17 dump restored into a new disposable database with the same Alembic revision, 116 public tables and sentinel data; the application connected to the restored database. This did not touch production.

The migration/restore run is on `732760`; the full release-browser run is on `0f393`. The intervening `0f393` commit updates `qa/release_manifest.json` to follow extracted model ownership. Because the final release rule requires the full combined candidate on one exact SHA, `clean_full_regression` remains NOT_TESTED until that same-SHA rehearsal is repeated. Shop's visual/role checks are green, but real Paystack sandbox and R2 provider checks remain NOT_TESTED. The release remains BLOCKED by provider, staging retrieval/citation, monitoring, B2B viewability and final one-SHA gates.

## 2026-11-13 — consolidated architecture candidate and release evidence

Current main is `64930add02dad22074500c3e6aa48ced19524e81` (documentation-only update); the underlying code head `72f08742832dbc8a4b09469fadb72eea06ddf6da` had 11 observed push-triggered workflows, all successful. The single consolidated architecture PR is [#79](https://github.com/apexstudying-cmd/prepza/pull/79), still draft at candidate head `0c29859b3eb3b7acf3593e97eb9d08c57ac96acc`. Alternate ChatDetail PR #80 was closed so this boundary is reviewed in one integration PR.

The candidate extracts active DocumentReader (243 lines), ChatDetail (582), Home, Explore, generated-study screens, AppShell (62), BottomNav (56), and the app-navigation hook (57). AdminSection (172) and its controller/view boundaries (934-line controller) were already on main. The current files remain substantial: `frontend/src/App.tsx` is 3,051 lines and `app.py` is 8,791 lines. Remaining active inline frontend boundaries include Upload, UploadShareChoice, Processing, PublishLibrary and Subscription/Payment screens; `app.py` still contains large document, library, group, follow, notification, subscription/ambassador and base-chat route groups. The old inline ChatsScreen and DocumentStudyScreen declarations are unmounted; do not extract them merely to reduce line counts.

**Exact candidate verification:** Frontend Build [43389767091](https://github.com/apexstudying-cmd/prepza/actions/runs/43389767091) passed 170 source/transform contracts, 5 offline Library tests, audits, TypeScript, service-worker checks and production build. Backend Shared Extension [43389767160](https://github.com/apexstudying-cmd/prepza/actions/runs/43389767160) passed 45 tests. Other triggered PR workflows passed; StudyHub Library Flow [43389767147](https://github.com/apexstudying-cmd/prepza/actions/runs/43389767147) was SKIPPED by path condition. Release Browser [43389767185](https://github.com/apexstudying-cmd/prepza/actions/runs/43389767185) passed responsive phone/tablet, Shop buyer/seller/admin, B2B browser-to-ledger, 99 disposable PostgreSQL tests, online/offline Study Hub and generated-artifact/podcast replay. The 16-image screenshot artifact is [14020905208](https://github.com/apexstudying-cmd/prepza/actions/runs/43389767185/artifacts/14020905208).

Shop visual review confirms the navy/gold shell, compact underline tabs, white cards, readable filter hierarchy, KES 100 fee disclosure and unchanged five-item bottom navigation. No buyer checkout/cart/escrow/payout or automatic recurring seller fee was introduced. A small global issue remains: the existing Admin Platform floating control overlaps the bottom navigation on the admin screenshot; fix its position without adding a tab.

**Next bounded work:** extend `.github/workflows/postgres-backup-restore.yml` path filters to include `**/*.py`, then run populated-database migration and PostgreSQL 17 backup/restore on the same candidate SHA. The previous rehearsal [43171200015](https://github.com/apexstudying-cmd/prepza/actions/runs/43171200015) passed on older commit `73276018786bdaf007396c514fa0f358145138a7`; therefore `clean_full_regression` remains NOT_TESTED. Continue the active Upload/Processing and PublishLibrary/Subscription/Payment boundaries with tests first, then extract backend route groups one at a time. Fix the Admin Platform floating-control overlap without changing the five tabs. Close the remaining staging/provider, page-text/index invalidation/citation, external monitoring, B2B viewability and Home/PWA checks. Release remains **BLOCKED**.

## 2026-11-14 — exact candidate, Shop role journeys and database rehearsal

Current main before this evidence-only update is `02fcdfb12ab065d6613b08bd82d031cc3bb109ea` (documentation-only; underlying runtime main remains `72f08742832dbc8a4b09469fadb72eea06ddf6da`). The single consolidated architecture PR [#79](https://github.com/apexstudying-cmd/prepza/pull/79) remains draft at exact head `edcfad751e4f3774e297219ecbb4c22cc31ef854` (123 commits ahead and 2 behind main). No code was merged.

**Exact-head verification on `edcfad751e4f3774e297219ecbb4c22cc31ef854`:**
- Frontend Build [43566535402](https://github.com/apexstudying-cmd/prepza/actions/runs/43566535402) passed 170 source/transform contracts, 5 offline Library tests, functional-wiring and ORM/schema audits, TypeScript, service-worker validation and production build.
- Release Browser/Cross-System Regression [43566535290](https://github.com/apexstudying-cmd/prepza/actions/runs/43566535290) passed production image build, disposable PostgreSQL/Redis, Alembic and controlled SQL-ledger migrations, phone-small (360x800), phone-standard (390x844), tablet-portrait (768x1024), Shop buyer/seller/admin, B2B browser-to-ledger, 99 PostgreSQL QA tests (3,536 warnings), online/offline Study Hub and generated-artifact/podcast Blob replay, screenshot upload and cleanup.
- PostgreSQL Backup Restore Rehearsal [43566535421](https://github.com/apexstudying-cmd/prepza/actions/runs/43566535421) passed both existing-database upgrade/data preservation and PostgreSQL 17 custom-format backup/restore on the same exact SHA. The prior-revision database was upgraded to Alembic head `20261030_shared_study_streak` without losing the seeded document/material; the dump restored into a separate database with matching Alembic state, table count and sentinel, and the application smoke-tested against the restored database.
- All 17 triggered PR workflows succeeded on this head. StudyHub Library Flow [43566535404](https://github.com/apexstudying-cmd/prepza/actions/runs/43566535404) was SKIPPED by its path condition and is not counted as a pass. The one-SHA `clean_full_regression` gate is now PASS for this candidate.
- Responsive/role screenshot artifact [14102507070](https://github.com/apexstudying-cmd/prepza/actions/runs/43566535290/artifacts/14102507070) contains 17 images. Reviewed Home/Shop phone views, Shop tablet browse, buyer sent-message, seller listing and admin moderation.

**Shop and shell changes verified:** the browser fixture now registers the seller's real E2EE public key before buyer contact, reuses that seller browser context, and verifies an encrypted in-app message is sent. Seller pause/sold and the KES 100 paid listing form passed; admin approve/reject, report resolution and payment review passed. The Admin Platform floating control was moved 8px higher (68px to 76px plus safe-area inset); the browser assertion now confirms the required clearance above the existing bottom navigation. No tab, Quick Action or business rule changed.

The classifieds contract remains KES 100 per item per manually renewed 30-day period including the first, payment verification and moderation before publication, buyer contact by Prepza chat or WhatsApp, and no buyer checkout/cart/escrow/payout or automatic recurring fee. Real Paystack sandbox checkout/webhooks and R2 object/header operations remain NOT_TESTED.

**Next architecture work:** the active Upload/UploadShareChoice/Processing flow is now module-owned and exact-head verified. Next, extract `PublishLibraryScreen` with a test-first, module-aware retarget of `tools/apply_library_publish_context_ux.py`; then handle Subscription/Payment boundaries and remaining backend route/service/model groups. `AdminSection` and its controller/view split are already module-owned. Do not extract the unmounted legacy `ChatsScreen` or `DocumentStudyScreen` merely to lower line counts. Current `App.tsx` is 2,780 lines and `app.py` is 8,791 lines.

**Still blocking release:** safe staging evidence for Paystack, SES, bounded OpenAI and R2/audio providers; page-text/observability migrations and native-text-only backfill; human retrieval/citation review; external Sentry notification and request-ID propagation; the B2B client-observed 50%-visible/1.5-second dwell limitation; Home/PWA sign-off; and production deployment/monitoring authorization. Release remains **BLOCKED**. No production data, live payment, deployment, new paid service or billable GPU operation was used.


## 2026-11-14 — Upload flow extraction verified on the consolidated candidate

The active UploadScreen, UploadShareChoiceScreen and ProcessingScreen now live in frontend/src/screens/upload/UploadFlowScreens.tsx. App.tsx remains the route/state owner and injects its existing TopBar. Shared file helpers are in frontend/src/lib/fileUtils.ts; the eight upload types, 50 MiB upload limit, 20 MiB chat attachment limit and image types are in frontend/src/screens/upload/uploadConfig.ts. App.tsx is 2,780 lines; app.py remains 8,791 lines.

**Exact code head:** c494d147393035ac40bc8875f62d1ff6339c477a, in the single draft integration PR [#79](https://github.com/apexstudying-cmd/prepza/pull/79).

- Frontend Build [43570716681](https://github.com/apexstudying-cmd/prepza/actions/runs/43570716681) PASS: 179 source/transform tests, 5 offline Library tests, functional wiring and ORM/schema audits, TypeScript, service-worker validation and production Vite build.
- Release Browser/Cross-System Regression [43570716679](https://github.com/apexstudying-cmd/prepza/actions/runs/43570716679) PASS: production image, disposable PostgreSQL/Redis, Alembic/SQL ledger, 360x800/390x844/768x1024 responsive checks, Shop buyer/seller/admin, B2B browser-to-ledger, 99 PostgreSQL QA tests, online/offline Study Hub and generated-artifact replay, screenshot upload and cleanup.
- PostgreSQL Backup Restore Rehearsal [43570716644](https://github.com/apexstudying-cmd/prepza/actions/runs/43570716644) PASS on the same SHA: existing-database upgrade/data preservation and PostgreSQL 17 custom-format backup/restore both passed, including application smoke tests against restored data.
- All 17 triggered workflows succeeded. StudyHub Library Flow [43570716663](https://github.com/apexstudying-cmd/prepza/actions/runs/43570716663) was SKIPPED by path condition and is not counted as a pass.

One intermediate Frontend Build on ac06cbd29ba04a27ced5932a842ef1cf620f07cd failed because the Morio brand-mark source contract still counted the Processing screen's icon inside App.tsx. The test was retargeted to the new UploadFlowScreens owner while retaining the original minimum-count assertion; the final exact-head Frontend Build passed. No test was weakened.

The extracted component bodies preserve the original file validation, SHA-256 registration, CSRF, signed upload, one conflict-only confirmation retry, local-first offline File persistence, private-by-default sharing choice, 2.5-second processing polling, terminal-state handling, timer cleanup and route IDs. No API or business logic changed. The upload-flow source contract and shared helper ownership are documented in docs/architecture/UPLOAD_FLOW_EXTRACTION_MAP.md.

**Next:** extract PublishLibrary with its active transformer retargeted before moving the screen. Release remains **BLOCKED** by missing safe external-provider evidence, page-text/index invalidation and human citation review, external monitoring/request-ID delivery, B2B viewability limits, remaining architecture boundaries and deployment authorization.


## 2026-11-14 — PublishLibrary screen extraction (PR #79)

The active PublishLibraryScreen is now owned by frontend/src/screens/library/PublishLibraryScreen.tsx (241 lines). App.tsx remains the route/state owner, injects EmptyState, and is now 2,552 lines on the PR branch (down from 2,780 before this extraction); app.py remains 8,791 lines. The original publishing component body and route destinations were moved without changing the publish API, ready-document eligibility, rights confirmation, CSRF handling, or submission payload.

The active prebuild transformer tools/apply_library_publish_context_ux.py now targets the extracted module and is safe to run repeatedly. The new temporary-tree regression executes it twice and confirms the second run is a no-op. The upload/publish verifier now checks the extracted modules and shared navigation type.

- Frontend Build [43583027683](https://github.com/apexstudying-cmd/prepza/actions/runs/43583027683) PASS on PR head 8a78cd0e6ae87e8a08c3739b5aca50f9dbe493fd: 180 source/module/transform tests, 5 offline Library tests, upload/publish ownership verification, functional-wiring and ORM/schema audits, TypeScript, service-worker validation, and production Vite build.
- Full Release Browser/Cross-System Regression [43583027599](https://github.com/apexstudying-cmd/prepza/actions/runs/43583027599) PASS on the same application-code head: production image, disposable PostgreSQL/Redis and migrations, phone/tablet responsive checks, Shop buyer/seller/admin journeys, B2B browser-to-ledger, 99 disposable PostgreSQL tests, online/offline Study Hub and generated-artifact/podcast Blob replay, screenshot upload and cleanup. This is cross-system regression evidence, not a dedicated PublishLibrary usability study or live provider verification.
- PostgreSQL Backup Restore Rehearsal [43583027733](https://github.com/apexstudying-cmd/prepza/actions/runs/43583027733) PASS on the same application-code head: populated existing-database upgrade/data preservation and PostgreSQL custom-format dump/restore both passed. All 17 triggered PR workflows on that code head succeeded; StudyHub Library Flow [43583027630](https://github.com/apexstudying-cmd/prepza/actions/runs/43583027630) was skipped by path condition and is not counted as a pass.
- PR #79 remains draft and unmerged. No deployment, production database change, live payment, new paid service or billable GPU work was performed.

Subscription/Payment screens have now been extracted; verification is pending. See the [Subscription and payment extraction map](architecture/SUBSCRIPTION_PAYMENT_EXTRACTION_MAP.md). After verification, continue with backend route/service/model groups. Keep the overall release status separate; release remains BLOCKED by provider, retrieval/citation, monitoring, B2B viewability, Home/PWA and deployment gates.


## 2026-11-14 — Subscription/Payment characterization started

Before moving the five student billing screens, tests/test_subscription_screens_module_contract.py now characterizes the existing inline routes, lifted selectedPlan state, plan/status/usage endpoints, CSRF-protected Paystack redirect payload, duplicate-submit guard, payment-history status handling, pending-vs-failed messaging, and success-screen timer cleanup. The test is wired into Frontend Build and passed in [run 43583651298](https://github.com/apexstudying-cmd/prepza/actions/runs/43583651298): 185 source/module/transform tests and five offline Library tests passed, followed by TypeScript, production Vite build, service-worker and architecture audits. No payment was initiated. The screens were subsequently moved in the next implementation slice; see the current extraction status below. See [Subscription and payment screen extraction map](architecture/SUBSCRIPTION_PAYMENT_EXTRACTION_MAP.md).

## 2026-11-14 — Subscription/Payment screens extracted; verification pending

The five student billing screens now live in frontend/src/screens/billing/SubscriptionScreens.tsx (415 lines). App.tsx remains the route and selectedPlan owner and is now 2,130 lines, down from 2,552 before this extraction. Shared response types are in frontend/src/types/billing.ts; payment status metadata is in frontend/src/lib/paymentStatus.ts and AdminPlatform re-exports the same constant. App injects its existing ErrorState and EmptyState components.

The moved 390-line screen block was compared with its pre-extraction App.tsx source and is byte-for-byte identical after normalizing only the export/prop signatures. Existing plan/status/usage/history requests, CSRF-protected checkout payload, Paystack redirect, duplicate-submit guard, pending/failure handling, and six-second success redirect cleanup remain in place. No real/test payment was initiated.

The latest Frontend Build [43584116109](https://github.com/apexstudying-cmd/prepza/actions/runs/43584116109), Release Browser [43584116201](https://github.com/apexstudying-cmd/prepza/actions/runs/43584116201) and PostgreSQL Backup Restore [43584116228](https://github.com/apexstudying-cmd/prepza/actions/runs/43584116228) were queued at the time of this update. Do not mark the extraction verified until the Frontend Build passes; do not claim full cross-system regression until the Release Browser and backup/restore runs complete.


## 15 November 2026 — ambassador route boundary in progress

The active student-facing ambassador handlers are being moved from the Flask composition module into `ambassador_routes.py`. The existing `get_ambassador_settings`, `compute_ambassador_tier` and `generate_referral_code` helpers remain in `app.py` because referral lifecycle and first-payment hooks also use them. Route registration stays at the same point in startup (after notification preferences and before opportunity routes), with the same endpoint names, paths, methods, 5-per-hour limits and CSRF decorators. The existing PostgreSQL QA case `test_ambassador_payout_request_persists_bundle_and_rejects_duplicates` continues to protect payout persistence and referral reservation. New registry contracts cover route ownership, methods and guards. This extraction is **NOT_TESTED** until the new branch head's Backend Shared Extension, Frontend Build, Release Browser and backup/restore workflows finish.


## 17 November 2026 — student subscription route boundary extracted (PR #79)

The student-facing `/subscription/plans`, `/subscription/status` and `/subscription/upgrade` endpoints now live in `student_subscription_routes.py`. App still owns service/lifecycle helpers and passes the existing User/Payment models, DB, session-aware limiter, CSRF guard, subscription-status helper, Paystack transaction initializer and student-order helpers through the route registry. Registration remains at the original subscription section before ambassador routes.

The route bodies preserve the admin-configured Free/Plus/Pro plan response fields; manual session authentication and the existing 401/400/503/502 responses; the 1-per-20-second upgrade limiter and CSRF decorator; pending-checkout recovery without a second provider call; the existing Paystack plan-code, amount and monthly KES validation path; payment fields, student-order snapshot and redirect/reference response. The existing `student_subscription_billing.py` lifecycle/refund/recurring-webhook service was not moved or rewritten. `/payment-history` and the Paystack browser callback/webhook remain in `app.py` pending their own dependency/signature/idempotency characterization.

Code commit: `f42d447ddde2c5c72100884f83c2358c6e163535`.

- Backend Shared Extension Contract [44035476830](https://github.com/apexstudying-cmd/prepza/actions/runs/44035476830): PASS; compiles the new route module and runs backend boundary/compatibility tests including the new registry and route behavior contracts.
- Frontend Build [44035476389](https://github.com/apexstudying-cmd/prepza/actions/runs/44035476389): PASS; source-transform/offline Library checks, wiring/schema audits, TypeScript, service-worker validation and production Vite build.
- PostgreSQL Backup Restore [44035476520](https://github.com/apexstudying-cmd/prepza/actions/runs/44035476520): PASS; both existing-database upgrade/data-preservation and custom-format dump/restore jobs passed, including restored-data smoke test.
- Release Browser [44035476605](https://github.com/apexstudying-cmd/prepza/actions/runs/44035476605): IN_PROGRESS at this documentation update. Do not mark full cross-system regression on `f42d447` PASS until it completes.
- Workflow inventory at this update: 16 success, 1 in progress, 1 skipped by path condition.

No screen, styling, navigation item, API contract, plan price, entitlement, subscription period, webhook behavior or provider call was intentionally changed. No live/test payment, production data change, paid service or deployment was used. Release remains BLOCKED.

## 17 November 2026 — exact-head subscription candidate regression completed

The exact PR #79 head `33024391a7f230704cc74ce338905e13159db313` has completed its previously pending full verification:
- Release Browser/Cross-System Regression [44035945337](https://github.com/apexstudying-cmd/prepza/actions/runs/44035945337): PASS.
- Frontend Build [44035945354](https://github.com/apexstudying-cmd/prepza/actions/runs/44035945354): PASS.
- Backend Shared Extension Contract [44035945449](https://github.com/apexstudying-cmd/prepza/actions/runs/44035945449): PASS.
- PostgreSQL Backup Restore [44035945370](https://github.com/apexstudying-cmd/prepza/actions/runs/44035945370): PASS, both existing-database upgrade/data preservation and custom-format restore jobs.
- Workflow inventory: 17 triggered workflows succeeded; StudyHub Library Flow [44035945281](https://github.com/apexstudying-cmd/prepza/actions/runs/44035945281) was SKIPPED by path condition and is not counted as a pass.

This closes the pending automated migration, responsive/cross-system regression and exact-head CI evidence for the student-subscription route extraction. It does not close live-provider verification, retrieval/index/citation review, external monitoring/request-ID, independent B2B viewability, human Home/PWA sign-off or deployment authorization. Overall release remains BLOCKED; PR #79 remains draft and unmerged.


## 18 November 2026 — payment-history route boundary verified

The latest behavior-preserving backend slice is code commit 5cd6338a8435233d0480a1b6449a102f4786cdcc. The existing GET /payment-history handler moved from app.py into student_payment_history_routes.py; app.py delegates through route_registry.py at the original route position. The endpoint name, GET method, manual session authentication/401, user filter, subscription/add-on filter, descending creation-time order, response fields and legacy-content exclusion are unchanged. The new contract covers route/method, anonymous access, user/type filtering, ordering and response payload; the registry test protects explicit dependency forwarding and registration placement. The launch-wiring audit and backend workflow now include the module.

**Exact code-head evidence**
- Backend Shared Extension Contract [44255257558](https://github.com/apexstudying-cmd/prepza/actions/runs/44255257558): PASS, 94 tests passed.
- Frontend Build [44255257473](https://github.com/apexstudying-cmd/prepza/actions/runs/44255257473): PASS, 192 source/module tests + 5 offline Library tests; TypeScript, production Vite build and launch-wiring/audits passed.
- Release Browser/Cross-System Regression [44255257490](https://github.com/apexstudying-cmd/prepza/actions/runs/44255257490): PASS, 100 PostgreSQL QA tests (0 failed; 3,549 warnings), responsive phone/tablet, Shop buyer/seller/admin journeys, B2B browser-to-ledger, Study Hub offline lifecycle and generated-artifact replay.
- PostgreSQL Backup Restore [44255257455](https://github.com/apexstudying-cmd/prepza/actions/runs/44255257455): PASS; existing-database upgrade/data preservation and custom-format backup/restore jobs passed.
- Workflow inventory: 17 triggered workflows succeeded; StudyHub Library Flow [44255257439](https://github.com/apexstudying-cmd/prepza/actions/runs/44255257439) was SKIPPED by path condition and is not counted as a pass.
- Responsive screenshots: [artifact 14405628563](https://github.com/apexstudying-cmd/prepza/actions/runs/44255257490/artifacts/14405628563).

No provider calls, payment, UI, styling, navigation, database/production-data changes or deployment occurred. This is automated regression evidence, not live-provider or production certification.

**Next architecture boundary:** characterize the shared Paystack callback/webhook before moving it: HMAC signature rejection, authoritative transaction verification, retry/duplicate delivery, charge/subscription/refund dispatch and ambassador-transfer reconciliation. Keep the lifecycle service and registration order intact.

## 19 November 2026 — subscription billing registration restored; Shop regression blocker

Code commit [e094830](https://github.com/apexstudying-cmd/prepza/commit/e094830e323e9993c2b2dbef6844f9105a4b5523) restores the deleted tail of `student_subscription_billing.py` from its historical pre-truncation source. The function had ended inside the refund-quote route and returned `None`, leaving `_student_subscription_billing` without its handler map and removing the existing refund-request, cancellation and admin-refund route registrations. The original `record_usage`, `quote`, `subscription_created`, `recurring_charge`, `refund_webhook` and `subscription_webhook` mapping is restored. Current schema ownership and race-safe subscription upsert code were retained; no provider request was made.

A regression was added to `tests/test_local_qa_real_world.py` for route registration, missing-secret fail-closed behavior, subscription lifecycle dispatch, all five refund events, recurring-charge fallback and unknown-event acknowledgement. It is **NOT_TESTED on this head** because Release Browser failed before its full PostgreSQL QA step.

- Frontend Build [44472584288](https://github.com/apexstudying-cmd/prepza/actions/runs/44472584288): PASS.
- Backend Shared Extension Contract [44472584299](https://github.com/apexstudying-cmd/prepza/actions/runs/44472584299): PASS.
- Student Contract Validation [44472584308](https://github.com/apexstudying-cmd/prepza/actions/runs/44472584308): PASS.
- Admin Route Contract [44472584408](https://github.com/apexstudying-cmd/prepza/actions/runs/44472584408): PASS.
- PostgreSQL Backup Restore [44472584319](https://github.com/apexstudying-cmd/prepza/actions/runs/44472584319): PASS, including existing-database upgrade/data preservation and custom-format restore.
- Release Browser [44472584583](https://github.com/apexstudying-cmd/prepza/actions/runs/44472584583): FAIL. Phone/tablet responsive checks passed; the buyer opened ChatDetail and loaded the conversation, but the first in-app message POST returned `403 Missing or invalid CSRF token`. Seller/admin journeys, B2B, full PostgreSQL QA and offline/artifact checks were SKIPPED.
- Workflow inventory: 16 success, 1 failure, 1 skipped; StudyHub Library Flow [44472584302](https://github.com/apexstudying-cmd/prepza/actions/runs/44472584302) was skipped by path condition.

Next: trace the Shop contact-to-ChatDetail session/CSRF token continuity without weakening CSRF or changing the UI. Then rerun Release Browser so the new billing regression executes. The ambassador transfer branch also needs characterization: `_apply_paystack_transfer_result`, `initiate_paystack_transfer` and `sync_paystack_transfer_status` are referenced but no definitions were found in the current source tree. Do not invent transfer semantics or initiate live payouts. Release remains BLOCKED.

## 19 November 2026 — restore the subscription refund-request API and verify the exact PR #79 head

The previous exact-head Release Browser run [44474023200](https://github.com/apexstudying-cmd/prepza/actions/runs/44474023200) reached the Shop journeys and passed them, but its full PostgreSQL QA suite found a real subscription API regression: `/subscription/refund-request` was not registered. Inspection showed the existing refund-request write body had been left inside the GET `/subscription/refund-quote` handler. That made GET mutate refund state and removed the intended CSRF-protected POST route. The earlier Shop message 403 from run [44472584583](https://github.com/apexstudying-cmd/prepza/actions/runs/44472584583) did not reproduce in the later Shop browser runs; do not treat that transient failure as fixed by this billing patch.

Code commit [7d12cbf](https://github.com/apexstudying-cmd/prepza/commit/7d12cbfebbc2bf48f501cb25ad2f3d979aae4631) restores the intended separation: GET `/subscription/refund-quote` returns the existing quote payload without writes; POST `/subscription/refund-request` retains session authentication, CSRF protection, payment/plan validation, duplicate-request guard, existing upsert behavior and the original 201 response. The rest of cancellation, admin-refund and Paystack dispatch behavior is untouched. New `tests/test_student_subscription_billing_contract.py` verifies the exact route/method contract, read-only GET, anonymous 401, CSRF rejection, persisted request fields and duplicate 409. The backend workflow now compiles this module and runs the focused tests.

**Exact code-head evidence — 7d12cbfebbc2bf48f501cb25ad2f3d979aae4631**
- Backend Shared Extension Contract [44475284636](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284636): PASS, **96 tests passed**; the new refund-route contract is included.
- Frontend Build [44475284756](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284756): PASS, **192 source/module tests + 5 offline Library tests**; TypeScript, production build and launch-wiring audits passed. AdminSection boundary tests passed; no frontend/UI files were changed in this slice.
- Release Browser/Cross-System Regression [44475284585](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284585): PASS. Phone/tablet responsive checks passed; Shop buyer browse/save/report/ChatDetail/in-app message, seller listing/pause/sold, and admin moderation/payment-review journeys passed; B2B browser-to-ledger passed; full disposable PostgreSQL QA was **101 passed, 0 failed**; Study Hub offline lifecycle and all generated-material/podcast offline replays passed. Screenshot artifact: [14506038883](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284585/artifacts/14506038883).
- PostgreSQL Backup Restore Rehearsal [44475284651](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284651): PASS; existing-database upgrade preserved document/material rows and verified current schema, Shop tables and posting-payment review fields; custom-format backup/restore verified Alembic state, sentinel data, table counts and application smoke requests.
- AI Economics [44475284794](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284794): PASS, 81 tests. E2EE Security [44475284746](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284746): PASS, 16 tests. All other triggered workflows passed.
- Workflow inventory: **17 triggered workflows succeeded;** StudyHub Library Flow [44475284566](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284566) was SKIPPED by its path condition and is not counted as a pass.

This closes the exact-head automated regression for the current billing repair; it does **not** complete the architecture refactor. The shared Paystack callback/webhook remains in `app.py` and must be characterized before any extraction. Ambassador transfer helpers are still unresolved: `_apply_paystack_transfer_result`, `initiate_paystack_transfer` and `sync_paystack_transfer_status` are referenced but have no definitions in the current source tree. Recover their intended contract from history and mocks; never invent money-state transitions or initiate a live payout. Safe Paystack/R2 provider verification, retrieval/citation review, external monitoring, independently verified B2B viewability, Home/PWA sign-off and deployment authorization remain open. Overall release remains **BLOCKED**; PR #79 remains draft and unmerged.


## 2026-11-19 — ambassador transfer boundary characterization

Code/test commit [19a4c73](https://github.com/apexstudying-cmd/prepza/commit/19a4c7376bfa775b42c109ab3444683b3f0f1615) adds `test_ambassador_transfer_routes_delegate_to_mocked_provider_boundary` to the disposable PostgreSQL QA suite and traces it in `qa/release_manifest.json`. The test injects mocks for the existing admin approve/sync call sites and signed `transfer.success`, `transfer.failed`, and `transfer.reversed` webhook dispatch. It asserts only the helper call signatures and event status mapping; the mock deliberately makes no payout state transition.

Historical recovery did not find an implementation to restore. `admin_reconciled_ambassadors.py` was first added in commit [54108e7](https://github.com/apexstudying-cmd/prepza/commit/54108e732958c2907dab28b97082d9ba0717965c); its parent `a478144` already had the webhook call but no definitions for `initiate_paystack_transfer`, `sync_paystack_transfer_status`, or `_apply_paystack_transfer_result`. The current source tree also has no definitions. ORM comments describe recipient-code reuse and transfer-reference lookup, but do not specify failure/reversal state transitions. Do not infer those transitions or initiate payouts.

Exact-head verification on `19a4c7376bfa775b42c109ab3444683b3f0f1615`: Backend Shared Extension Contract 96 passed; Frontend Build 192 source/module + 5 offline Library tests passed with TypeScript and production build; Release Browser 102 PostgreSQL QA tests passed with 0 failures plus responsive, Shop, B2B, offline and generated-artifact journeys; PostgreSQL Backup Restore existing-database upgrade and custom restore passed. Seventeen triggered workflows succeeded; StudyHub Library Flow was skipped by its path condition.

Status: mocked call-boundary test PASS; production ambassador transfer implementation NOT_TESTED. The architecture refactor remains incomplete and release remains BLOCKED. No UI, production data, provider, live payment, payout, deployment or paid service was changed.


## 20 November 2026 — extract the administrative audit-log route (PR #79)

The existing GET `/admin/audit-logs` handler was the remaining small, self-contained administrative read route in `app.py`. It now lives in `admin_audit_routes.py`. `route_registry.py` forwards explicit `db`, `AuditLog`, `User`, and `require_admin` dependencies; `app.py` invokes the registry immediately after the existing `log_admin_action` helper and before control/admin route registration, preserving the original registration point.

The route implementation was moved without changing its contract: GET path and endpoint name; persisted `require_admin` guard; `days` default and 1–365 clamp; optional actor ID, case-insensitive action substring and exact target-type filters; newest-first ordering; 50-row pagination; actor email lookup; JSON detail parsing with string fallback; and the `{page, logs}` response shape.

New `tests/test_admin_audit_routes_contract.py` exercises the route against Flask and disposable SQLite, including anonymous 401, ordinary-user 403, suspended-admin 403, permitted-admin response, filters, pagination, ordering and detail serialization. `tests/test_backend_route_registry_contract.py` verifies explicit dependency forwarding and registration order. The Backend Shared Extension workflow now compiles the new module and runs its contract on pull requests and main pushes.

An intermediate run on commit `8edc15c` exposed a test-fixture issue: two rows shared the same timestamp while the test assumed a stable order for ties. The production query was intentionally left unchanged; the fixture now uses distinct timestamps and asserts the actual second-page contents. This was corrected in `5ddbf4d` and the final exact head below passes.

Exact-head verification on [a5d17da](https://github.com/apexstudying-cmd/prepza/commit/a5d17da6478333803966f263669db44d156d9c82): Backend Shared Extension [44686577859](https://github.com/apexstudying-cmd/prepza/actions/runs/44686577859) PASS — 100 tests, 6 warnings; Frontend Build [44686577881](https://github.com/apexstudying-cmd/prepza/actions/runs/44686577881) PASS — 192 source/module + 5 offline Library tests, TypeScript, Vite production build and audits; Release Browser [44686577870](https://github.com/apexstudying-cmd/prepza/actions/runs/44686577870) PASS — 102 PostgreSQL QA tests, 0 failures, responsive phone/tablet, Shop buyer/seller/admin, B2B browser-to-ledger, Study Hub offline lifecycle and generated-material/podcast replay; PostgreSQL Backup Restore [44686577998](https://github.com/apexstudying-cmd/prepza/actions/runs/44686577998) PASS — existing-database upgrade/data preservation and custom-format restore. Seventeen triggered workflows succeeded; StudyHub Library Flow [44686577858](https://github.com/apexstudying-cmd/prepza/actions/runs/44686577858) was SKIPPED and is not counted as a pass. Release Browser uploaded responsive screenshots as artifact 14606388788.

The refactor remains incomplete. Shared Paystack/ambassador transfer semantics, remaining backend service boundaries, retrieval/index/citation review and independent B2B viewability remain open. No user-facing UI or product behavior changed; release remains BLOCKED.


## 20 November 2026 — repair the Library screen module-ownership contract

Main advanced by one test-only commit, `7922fa0d27fb275382e9fa4f46bfe4f242acdcf3`, which corrected `tests/test_library_screen_module_contract.py`: the shared material helper import belongs to `frontend/src/screens/library/LibraryScreen.tsx`, not the app shell. PR #79 was one commit behind main. Applied the same contract correction on PR #79 in [`a48aefc`](https://github.com/apexstudying-cmd/prepza/commit/a48aefc81fa9f3f58d1d0ba9e7a3dbd04285c00e); no production file, screen behavior, API, navigation or styling changed. The assertion now verifies `from '../../lib/library'` in the owning screen module.

Exact application-code/test head `a48aefc81fa9f3f58d1d0ba9e7a3dbd04285c00e`:
- Backend Shared Extension Contract [44688623735](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623735): PASS — 100 tests, 6 warnings.
- Frontend Build [44688623559](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623559): PASS — 192 source/module tests and 5 offline Library tests; TypeScript, production Vite build, screen/offline/calling audits and launch-wiring audit passed.
- Release Browser/Cross-System Regression [44688623523](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623523): PASS — 102 PostgreSQL QA tests, 0 failures; production image, disposable PostgreSQL/Redis, Alembic and controlled migration ledger, phone/tablet responsive checks, Shop buyer/seller/admin journeys, B2B browser-to-ledger, Study Hub offline lifecycle, 12 generated-material replays and podcast audio Blob replay passed. The suite emitted 3,557 warnings, primarily existing deprecations. Screenshot artifact [14607827213](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623523/artifacts/14607827213).
- PostgreSQL Backup Restore Rehearsal [44688623724](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623724): PASS — existing-database upgrade/data preservation and PostgreSQL 17 custom-format backup/restore.
- Admin Route Contract [44688623534](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623534), Study Hub Runtime [44688623671](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623671), E2EE Chat [44688623554](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623554), B2B contract [44688623637](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623637), and the remaining triggered workflows: PASS.
- Workflow inventory: 17 triggered workflows succeeded; StudyHub Library Flow [44688623679](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623679) was SKIPPED by path condition and is not counted as a pass.

The current full regression confirms Shop buyer/seller/admin journeys and the existing KES 100 per-item, manually renewed 30-day classifieds rules remain intact. This is automated browser evidence, not a student usability study or live Paystack/R2 certification. The remaining architecture priority is to characterize Paystack webhook signature rejection, authoritative verification, retry/duplicate delivery and event dispatch before considering extraction. Ambassador transfer helper definitions and money-state transitions remain NOT_TESTED; do not invent them or initiate payouts. Release remains BLOCKED.


## 21 November 2026 — Paystack browser callback characterized on consolidated PR #79

Added `test_paystack_browser_callback_prefers_reference_then_trxref_and_fails_closed` to `tests/test_local_qa_real_world.py`. It protects the existing GET `/payment/paystack/callback` contract: `reference` takes precedence over `trxref`; `trxref` is used as fallback; missing reference redirects to the SPA with `payment_status=error`; provider verification exceptions also redirect to error; a successful sync forwards the existing payment status. The test is registered in `qa/release_manifest.json` with a focused pytest command. No production route, payment behavior, UI, styling, navigation, provider, payout or deployment code changed.

Exact code/test head [d7d1b3225cb1fe1357fb5f63efda6c37bf0b52d8](https://github.com/apexstudying-cmd/prepza/commit/d7d1b3225cb1fe1357fb5f63efda6c37bf0b52d8):
- Frontend Build [44874469107](https://github.com/apexstudying-cmd/prepza/actions/runs/44874469107): PASS — 192 source/module tests + 5 offline Library tests; TypeScript, production Vite build, offline/calling audits and launch-wiring audit passed.
- Backend Shared Extension Contract [44874469119](https://github.com/apexstudying-cmd/prepza/actions/runs/44874469119): PASS — 100 tests (6 warnings).
- Release Browser/Cross-System Regression [44874469205](https://github.com/apexstudying-cmd/prepza/actions/runs/44874469205): PASS — 111 disposable PostgreSQL QA tests, 0 failures (3,557 warnings); responsive phone/tablet, Shop buyer/seller/admin, B2B browser-to-ledger, Study Hub offline lifecycle and generated-material/podcast replay passed.
- PostgreSQL Backup Restore [44874469196](https://github.com/apexstudying-cmd/prepza/actions/runs/44874469196): PASS — existing-database upgrade/data preservation and PostgreSQL 17 custom-format backup/restore.
- 17 triggered workflows succeeded; StudyHub Library Flow [44874469268](https://github.com/apexstudying-cmd/prepza/actions/runs/44874469268) was SKIPPED by path condition. Responsive screenshot artifact: [14694698935](https://github.com/apexstudying-cmd/prepza/actions/runs/44874469205/artifacts/14694698935).

This is pre-extraction characterization only. Next safe architecture slice: move the browser callback alone into a small module with explicit injected `sync_paystack_payment_status`, preserving the route, endpoint, reference priority, error handling and SPA redirect exactly. Keep the shared webhook in `app.py` until the missing ambassador transfer helpers and their failure/reversal/idempotency money-state semantics are resolved; do not invent transitions or initiate a payout. PR #79 remains the single draft integration PR. Release remains BLOCKED by provider, retrieval/citation, observability, B2B viewability, human Home/PWA and deployment gates.


## 21 November 2026 — Paystack browser callback extraction completed

2026-11-21 — Paystack browser callback extraction and exact-head verification

The previously characterized GET `/payment/paystack/callback` has now been moved from `app.py` into `paystack_callback_routes.py`, registered through `route_registry.py` at the original registration point. The registrar receives the existing payment-status synchronizer explicitly; the app passes a late-bound wrapper so existing request-time test injection remains intact. The route path, GET method, endpoint name, `reference`-before-`trxref` selection, missing-reference behavior, provider exception handling, status forwarding and SPA redirect are preserved. The webhook remains inline and was not changed. No live payment, payout, production data or deployment was performed.

Exact PR #79 head `e768ced975c62ba8d2aea7deeeabddf66cfa0386`:
- Backend Shared Extension Contract [44890448239](https://github.com/apexstudying-cmd/prepza/actions/runs/44890448239): PASS — Python compilation and backend boundary/compatibility tests.
- Frontend Build [44890448103](https://github.com/apexstudying-cmd/prepza/actions/runs/44890448103): PASS — TypeScript and production frontend build plus source/module and launch-wiring checks.
- Release Browser and Cross-System Regression [44890448099](https://github.com/apexstudying-cmd/prepza/actions/runs/44890448099): PASS — full release browser and cross-system suite.
- PostgreSQL Backup Restore Rehearsal [44890448130](https://github.com/apexstudying-cmd/prepza/actions/runs/44890448130): PASS — existing-database upgrade/data preservation and disposable custom-format backup/restore.
- Workflow inventory: 17 triggered workflows succeeded. StudyHub Library Flow [44890448198](https://github.com/apexstudying-cmd/prepza/actions/runs/44890448198) was SKIPPED by its path condition and is not counted as passing.

Next architecture work is not another payment-state rewrite. Keep the shared webhook in `app.py` until the absent `initiate_paystack_transfer`, `sync_paystack_transfer_status` and `_apply_paystack_transfer_result` implementations and their failure/reversal/idempotency semantics are recovered or specified. Do not invent money-state transitions or initiate payouts. Then continue with the remaining document/generation and base-chat boundaries using focused behavior contracts before extraction. Release remains BLOCKED; PR #79 remains draft and unmerged.


## 22 November 2026 — repair the stale-CSRF Shop fixture and verify exact PR #79 head

The previous exact PR #79 head `9042e7b5e5fa9fe1a35245e8d57ee3d61ae1cfc9` reached the Shop buyer chat but failed before sending a message. This was a browser-test fixture defect, not a production screen failure: the init script initialized `window.__prepzaTestStaleChatPostOverrides` to zero and incremented it only when the message POST was sent, while the test read a different property and incorrectly expected one before arming/sending the request.

Commit [2627b210](https://github.com/apexstudying-cmd/prepza/commit/2627b21020b2841fc9ab8974ac6fca0581ad624b) corrects the pre-send assertion to read the initialized counter and expect zero. The existing post-send assertions remain strict: exactly one stale-header override and exactly two message attempts (the injected 403 followed by the successful response). The existing ChatDetail recovery only retries a 403 whose server error explicitly identifies CSRF; authorization, membership, validation and other failures are not retried. No screen markup, styling, navigation, API contract, server guard or product behavior was changed by this fixture correction.

Exact application-code/test head `2627b21020b2841fc9ab8974ac6fca0581ad624b` on 2026-11-22:

- Frontend Build [44995165021](https://github.com/apexstudying-cmd/prepza/actions/runs/44995165021): **PASS** — 192 frontend source/module tests and 5 offline Library tests; TypeScript, production Vite build, screen/offline/calling audits and launch-wiring audit passed.
- Backend Shared Extension Contract [44995164973](https://github.com/apexstudying-cmd/prepza/actions/runs/44995164973): **PASS** — 102 tests, 6 warnings.
- Release Browser and Cross-System Regression [44995164976](https://github.com/apexstudying-cmd/prepza/actions/runs/44995164976): **PASS** — 111 PostgreSQL QA tests, 0 failures (3,557 warnings); production image, disposable PostgreSQL/Redis, Alembic and SQL migration ledger, responsive phone-small (360x800), phone-standard (390x844), tablet-portrait (768x1024), Shop buyer/seller/admin, B2B browser-to-ledger, Study Hub offline lifecycle, generated-material replay and podcast audio Blob replay all passed.
- PostgreSQL Backup Restore Rehearsal [44995164982](https://github.com/apexstudying-cmd/prepza/actions/runs/44995164982): **PASS** — populated prior-revision database upgrade preserved document/material rows and verified the current schema; PostgreSQL 17 custom-format backup restored into a separate disposable database and passed application smoke checks.
- Workflow inventory: **17 triggered workflows succeeded; 1 path-conditioned StudyHub Library Flow was SKIPPED** ([44995164917](https://github.com/apexstudying-cmd/prepza/actions/runs/44995164917)). The skipped workflow is not counted as a pass.
- Responsive screenshot artifact: [14742778901](https://github.com/apexstudying-cmd/prepza/actions/runs/44995164976/artifacts/14742778901).

The Shop browser run specifically passed the buyer in-app message path after one injected stale-CSRF 403 and exactly one successful retry. Seller listing/pause/sold and admin moderation/payment-review paths passed. B2B browser-to-ledger checks passed, including offscreen/offline no-charge, continuous-visibility qualification, lost-response UUID replay and duplicate-click protection.

At this verified head, `frontend/src/App.tsx` is 2,066 lines and `app.py` is 5,789 lines. These are structural observations, not size targets. AdminSection remains split into its dispatcher, state/effect controller and render-only views; the active frontend route-switch screens are module-owned. The backend still has substantial inline document/generation and base-chat route groups.

**Next architecture priority:** map the remaining document/generation and base-chat handler dependencies, preserve authorization/CSRF/state/response contracts with focused tests, then extract one genuinely cohesive boundary at a time. Keep the Paystack webhook in `app.py` until the missing ambassador transfer helpers and their failure/reversal/idempotency money-state semantics are recovered or specified. Do not invent payout transitions or initiate transfers. Release remains **BLOCKED** by safe provider staging, retrieval/citation review, external monitoring/request-ID delivery, independently verifiable B2B viewability, human Home/PWA sign-off and deployment authorization.


## 24 November 2026 — extract the base-chat read boundary

Moved only the existing GET `/chats/<int:conversation_id>` and GET `/chats/<int:conversation_id>/messages` handlers from `app.py` into `chat_read_routes.py`. The new route registrar receives the existing `Message` model, `CHAT_PAGE_SIZE`, membership-scoped `_get_chat_or_404` guard and existing serializers explicitly through `route_registry.py`. Registration remains immediately after `create_chat`, where the original decorators were located. The original endpoint names, paths, GET methods, 401/404 responses, serializers, optional `before_id`, descending `(created_at, id)` query ordering, page limit and chronological response ordering are preserved. Message creation, writes, attachment handling, E2EE, realtime hooks and frontend screens remain untouched.

The backend workflow now compiles `chat_read_routes.py` and runs `tests/test_chat_read_routes_contract.py` on PR and main-push paths. Four focused Flask tests verify route/method identity, anonymous access, membership scoping, response payload, pagination/filter/order, registry dependency forwarding and registration position. Exact code/test head [9afc1eee](https://github.com/apexstudying-cmd/prepza/commit/9afc1eee078042c765d3ea48eb25ec78173830df): Backend Shared Extension [45338511183](https://github.com/apexstudying-cmd/prepza/actions/runs/45338511183) **PASS — 110 tests, 13 warnings**; Frontend Build [45338511029](https://github.com/apexstudying-cmd/prepza/actions/runs/45338511029) **PASS — 192 source/module + 5 offline Library tests, TypeScript and production Vite build**; E2EE Chat [45338510869](https://github.com/apexstudying-cmd/prepza/actions/runs/45338510869), E2EE Security [45338510763](https://github.com/apexstudying-cmd/prepza/actions/runs/45338510763) and PostgreSQL Backup Restore [45338510877](https://github.com/apexstudying-cmd/prepza/actions/runs/45338510877) **PASS**. Sixteen triggered workflows had succeeded and one was SKIPPED; Release Browser [45338511095](https://github.com/apexstudying-cmd/prepza/actions/runs/45338511095) remained IN_PROGRESS at the time of this record. Full exact-head cross-system regression is therefore still pending.

The extraction is intentionally limited to two read endpoints. Keep the remaining base-chat write and attachment routes in place until their coupled authorization, transaction, event and E2EE contracts are separately mapped. Next architecture priority: map document/generation dependencies and establish permission, index-invalidation and citation contracts before another move. Release remains BLOCKED.

## 26 November 2026 — exact PR #79 head reconciliation and document/generation dependency map

Inspected current main, all open PRs, PR #79's complete current metadata/diff, release records, Shop UX/QA records and the exact-head workflow inventory. PR #79 remains the sole open PR, draft and unmerged; branch `refactor/architecture-boundaries-2026-11` currently points to `6f1ef09e15b1f0ae4bf059e70d86518c76be1f2a`. Main remains `7922fa0d27fb275382e9fa4f46bfe4f242acdcf3`; its Library screen test correction is already present in the PR tree. On exact PR head `6f1ef09`, all 17 triggered workflows completed successfully and StudyHub Library Flow was SKIPPED by its path condition (not a pass). Release Browser/Cross-System Regression, Frontend Build, Backend Shared Extension, E2EE, B2B, AI generation, PostgreSQL backup/restore and remaining triggered checks are terminal-success. See the exact commit's [workflow inventory](https://github.com/apexstudying-cmd/prepza/commit/6f1ef09e15b1f0ae4bf059e70d86518c76be1f2a/checks).

Document/generation dependency inspection found that the native reader routes are already module-owned by `document_reader_routes.py`; do not duplicate that boundary. The remaining exact-artifact GET `/documents/<document_id>/materials/<material_id>` is still in `app.py`. It depends on the login guard, session identity, `Document` and `GeneratedMaterial` models, `_can_study_document`, JSON payload decoding, and the private/shared scope-owner invariants. Generation POST routes additionally share quota/entitlement, requested-material resolution, job persistence/recovery, usage/activity accounting and asynchronous dispatch. These are not yet a clean independent route group. Extracting handlers before separating those shared services would risk changing ownership, private artifact visibility, retry semantics or metering. Therefore this run records the dependency map and does not move coupled production handlers. Next safe code work: add focused runtime tests for exact generated-material scope/owner authorization (owner-private, owner-shared, cohort-shared, foreign-private, removed/unavailable document, wrong content, non-ready/empty payload), then extract only the isolated read endpoint with explicit dependencies if those tests can exercise the current behavior unchanged.

No production code, UI, styling, navigation, schema, provider, payment, production data or deployment was changed. Shop architecture/UX and business rules remain unchanged; automated role/responsive evidence is not a substitute for human usability sign-off. Release remains BLOCKED by provider staging, retrieval/index/citation review and controlled backfill, external monitoring delivery, independently verifiable B2B viewability, human Home/PWA sign-off and deployment authorization.


## 2026-11-27 exact-head verification reconciliation

Exact PR #79 head 7e4d61effb33c0fe8ab40b8d17c4f811c265e638 (2026-11-27): 18 associated workflow runs are terminal; 17 succeeded and StudyHub Library Flow 45954167514 was skipped by its path condition (not counted as PASS). Release Browser/Cross-System Regression 45954167402, Frontend Build 45954167453, Backend Shared Extension 45954167716, E2EE Chat 45954167361, E2EE Security 45954167343, PostgreSQL Backup Restore 45954167559, AI generation 45954167358, B2B contract 45954167377, Admin Route 45954167344, Student Contract 45954167579, Student Frontend 45954167524, Academic Catalog 45954167544, Study Hub Runtime 45954167407, Study navigation 45954167373, AI economics 45954167383, Prepza Control API 45954167469 and Kokoro 45954167541 all completed successfully.

The Release Browser run above confirms the generated-material/document permission and existing Shop buyer/seller/admin regression suite on this exact head. It does not replace human Shop/Home/PWA sign-off or live provider validation. The current implementation still has the exact-artifact GET route `/documents/<document_id>/materials/<material_id>` in `app.py`; before extracting it, add runtime contracts for owner-private, owner-shared, cohort-shared, foreign-private, removed/unavailable document, wrong content association, non-ready and empty-payload cases. The native document-reader routes are already module-owned; do not duplicate that extraction. Keep generation POST/job recovery/quota/usage paths coupled until their shared service boundaries are characterized. No UI, styling, navigation, Shop rules, provider credentials, live payments, production data or deployment changed in this verification reconciliation. Release remains BLOCKED by provider staging, citation/index review, external monitoring, independent B2B viewability, human UX sign-off and deployment authorization.


## 2026-12-05 — generated-material authorization edge cases

Added two explicit denial cases to `tests/test_generated_material_routes_contract.py`: shared material on a cohort document the viewer is not authorized to study, and material access after the document is marked removed. The test permission fixture now rejects removed documents, matching the production `_can_study_document` contract. Existing owner-private, owner-shared, authorized cohort-shared, foreign-private, wrong-content, non-ready and empty-payload cases remain. Test-only change; production route, permission implementation, response contract, UI and product behavior are unchanged.

Prior exact PR head `162fb941eb22fa2aa51a7408af6d89ad2985ca96` had 17 triggered workflows PASS and StudyHub Library Flow SKIPPED by path condition. This evidence does not verify the new test commit `f78409226b04700663ccf1e6a85b2db77330e0ed`; its exact-head Backend Shared Extension and Release Browser runs must complete before the new cases are marked PASS. Main remains `7922fa0d27fb275382e9fa4f46bfe4f242acdcf3`; PR #79 remains the sole open PR, draft and unmerged. Release remains BLOCKED.


## 2026-12-06 — generated-material authorization contract correction

The exact-head Backend Shared Extension run on `ace3589d0260063df37a3d44955636b2cbc20b91` compiled the backend modules and ran 115 tests: 114 passed, one failed. The sole failure was the denial-matrix test's expected error text for `unapproved-cohort-shared`. The route first applies `can_study_document` and intentionally returns the established `Document not found` response before it looks up generated material. This is consistent with the existing inaccessible-document contract and avoids disclosing material existence. The production route and authorization logic were not changed.

Corrected only the test expectation in commit [6897e65](https://github.com/apexstudying-cmd/prepza/commit/6897e65bad9c9571eb99cbb662d40a65314c01f4). The unauthorized cohort case now expects the same fail-closed document response as other inaccessible-document cases; the authorized cohort-shared case and material-level denial cases retain their distinct checks. Exact-head CI for the correction is pending; this is NOT_YET_VERIFIED, not a pass. Release remains BLOCKED.


## 2026-12-06 — removed-document denial expectation follow-up

The exact-head Backend Shared Extension run for test commit `6897e65bad9c9571eb99cbb662d40a65314c01f4` still reported 114 passed and one failed. The remaining failure was the `removed-document` case: the route's document-level `can_study_document` check rejects removed documents before material lookup, so its established response is `Document not found`, not `Study material not found`. Updated the test-only expectation in [2632f62](https://github.com/apexstudying-cmd/prepza/commit/2632f621ae823050bd3d0a6db474d3b32fe9809e). The production permission helper and response behavior are unchanged. Exact-head CI for this correction is pending; the matrix remains NOT_YET_VERIFIED. Release remains BLOCKED.


## 2026-12-06 — exact-head authorization and release regression verified

PR #79 remains the only open PR, draft and unmerged, on `refactor/architecture-boundaries-2026-11`; exact head `55c6849aae284495d8c3be1015a3cf45be0a47f0`, targeting `main` at `7922fa0d27fb275382e9fa4f46bfe4f242acdcf3`. The branch is one commit behind main; the only main-side change is the Library screen module-contract assertion correction in `tests/test_library_screen_module_contract.py`, which checks the extracted screen's relative import rather than an obsolete App.tsx import. No merge was performed.

Exact-head GitHub Actions inventory: 18 runs, 17 succeeded and StudyHub Library Flow was skipped by its path condition (not counted as PASS). Backend Shared Extension [47620446792] passed **115 tests, 0 failures, 13 warnings**, including the generated-material authorization matrix. This closes the previously pending test-only correction: owner-private, owner-shared, authorized cohort-shared, unauthorized cohort-shared, foreign-private, removed-document, wrong content association, non-ready and empty payload are covered. Unauthorized cohort and removed-document requests are rejected at the document permission check with the established `Document not found` response; production permission and route behavior were not changed.

Release Browser/Cross-System Regression [47620446626] passed **113 PostgreSQL QA tests, 0 failures** (3,604 warnings), plus phone/tablet responsive smoke, Shop buyer/seller/admin journeys, B2B browser-to-ledger regression and Study Hub offline lifecycle and artifact replay. Frontend Build [47620446905] passed TypeScript, production Vite build, screen-loading/offline/calling architecture audits and launch-wiring validation. PostgreSQL Backup Restore Rehearsal [47620446723] succeeded. The production bundle emitted a >500 kB chunk-size advisory; it did not fail the build. These are PR-branch checks, not production deployment or live provider evidence.

This run was a documentation/QA-ledger reconciliation only. No application code, UI, styling, navigation, API behavior, authorization logic, schema, Shop rule, provider operation, payment, production data or deployment changed. The release remains **BLOCKED**. Provider verification, ambassador transfer semantics, page-text/index/citation review, external monitoring delivery, independent B2B viewability, human Shop/Home/PWA sign-off, performance and deployment readiness remain unresolved.


## 2026-12-07 — base-chat write boundary mapping and exact-head reconciliation

Inspected current main, all open PRs, PR #79, its changed-file inventory, release records and current backend route ownership. PR #79 remains the sole open PR, draft and unmerged, targeting main `7922fa0d27fb275382e9fa4f46bfe4f242acdcf3`. At the start of this run its exact head was `3aa33094bacd351e8aed7d0ade650b65dc5b5977`; the commit is documentation-only on top of the previously verified application/test head `55c6849aae284495d8c3be1015a3cf45be0a47f0`.

The exact-head workflow inventory for `3aa33094` is terminal: **18 associated workflows, 17 success and one path-conditioned skip** (StudyHub Library Flow, not counted as PASS). Key checks succeeded: [Backend Shared Extension](https://github.com/apexstudying-cmd/prepza/actions/runs/47647826044), [Frontend Build](https://github.com/apexstudying-cmd/prepza/actions/runs/47647826019), [Release Browser and Cross-System Regression](https://github.com/apexstudying-cmd/prepza/actions/runs/47647826073), and [PostgreSQL Backup Restore Rehearsal](https://github.com/apexstudying-cmd/prepza/actions/runs/47647825974). No workflow failure was present in this inventory. These are CI/disposable-environment results, not live provider checks or production deployment.

Added [CHAT_WRITE_EXTRACTION_MAP.md](architecture/CHAT_WRITE_EXTRACTION_MAP.md), a dependency/contract map for the remaining base-chat writes. It separates message-request lifecycle, chat creation/reuse, send/edit/delete, Study Hub source sharing/import, read-state/group metadata, and two-phase attachment upload. It records the existing CSRF, membership, E2EE, idempotency, DB transaction, realtime dispatch and storage dependencies, and explicitly avoids overlapping the already-extracted `chat_read_routes.py` or the separate group/E2EE registrar. No production route, model, frontend, UI, styling, navigation, API behavior, schema, provider, payment or product rule changed.

Next code task: add real Flask/database runtime contracts for message-request directionality and create-chat reuse/follower restrictions before extracting that lifecycle. Do not move the higher-risk message-send path until its idempotency/concurrency, E2EE, attachment ownership and commit-before-realtime-dispatch contracts have runtime coverage. The generation POST/job/quota/usage group also remains coupled and must be mapped separately.

Release remains **BLOCKED**. Paystack ambassador-transfer helpers and money-state semantics are unresolved; provider staging (Paystack/SES/OpenAI/R2/audio), native page-text migration/backfill and human-reviewed citations, external Sentry delivery/request-ID propagation, independent B2B viewability, human Shop/Home/PWA sign-off, performance and deployment authorization remain open. No live transaction, production data change or deployment occurred.


## 2026-12-08 — chat request lifecycle regression pending verification

A real disposable-PostgreSQL test was added on PR #79 to characterize follower-only direct-message request directionality, recipient acceptance, accepted-chat visibility, and reuse by the original sender. Test commit: `8064d51bb4c7fc42e6e1d8744d2d5d504f687779`. QA notes and actual test record explicitly mark this test NOT_TESTED because no GitHub Actions run was returned for that commit when checked. Next: obtain a focused disposable-PostgreSQL run and exact-head Backend Shared Extension + Release Browser results before extracting this route lifecycle. Do not treat the previous green head as verification for the new test.




## 2026-12-09 — follower-only direct-chat lifecycle verified on exact PR head

PR #79 remains the sole open PR, draft and unmerged, targeting main `7922fa0d27fb275382e9fa4f46bfe4f242acdcf3`. Exact head: `29e103c76ef16c36247a8fd89533400769663916`.

The corrected `test_follower_only_direct_chat_request_direction_acceptance_and_reuse` uses dedicated sender and recipient users rather than the suite's shared student pair. It verifies a non-follower's request to a `who_can_message=followers` recipient is created pending (201), visible only to the recipient, absent from both accepted chat lists, accepted by the recipient, then reused by the original sender (200) without a duplicate conversation.

Exact-head GitHub Actions inventory: 18 pull-request workflows; 17 succeeded and StudyHub Library Flow was skipped by its path condition (not counted as PASS). Release Browser/Cross-System Regression [48063436205](https://github.com/apexstudying-cmd/prepza/actions/runs/48063436205) PASS; Backend Shared Extension Contract [48063436245](https://github.com/apexstudying-cmd/prepza/actions/runs/48063436245) PASS; Frontend Build [48063436231](https://github.com/apexstudying-cmd/prepza/actions/runs/48063436231) PASS; PostgreSQL Backup Restore Rehearsal [48063436436](https://github.com/apexstudying-cmd/prepza/actions/runs/48063436436) PASS, including existing-database upgrade/data preservation and PostgreSQL custom dump/restore.

This closes the prior NOT_TESTED state for the isolated follower-only create/request/accept/reuse test. It does **not** yet justify extraction: recipient decline/delete behavior, CSRF/unauthorized cases and explicit route-registration dependency contracts still need characterization. No production code, UI, navigation, schema, E2EE behavior or product rule changed. Release remains BLOCKED by provider, transfer semantics, retrieval/citation, monitoring, independent B2B viewability, human UX, performance and deployment gates.


## 2026-12-10 — requester-side decline authorization assertion

Added a regression assertion to `test_follower_only_direct_chat_request_direction_acceptance_and_reuse`: the original requester attempts `POST /chats/<id>/decline-request`, receives the existing `404 {"error":"Message request not found"}` response, and the pending request remains visible to its recipient. This tests the existing recipient-only authorization rule without changing production code. Commit: `3864539d42316d3b401aa09297a009241aab6e6f`.

**Verification: NOT_TESTED on this head.** The pull-request workflow query returned no runs when checked. The new assertion still requires disposable-PostgreSQL execution and exact-head Release Browser/Backend CI. Previous green results on `29e103c` do not cover this new assertion. Do not extract the lifecycle yet. Release remains BLOCKED.


## 2026-12-10 — requester decline regression verified on exact PR head

Application/test commit [`3864539d`](https://github.com/apexstudying-cmd/prepza/commit/3864539d42316d3b401aa09297a009241aab6e6f) adds a real-world QA assertion that the original requester cannot decline their own pending follower-only message request: the endpoint returns the existing `404 {"error":"Message request not found"}` response, and the request remains visible to the recipient. The test then continues through recipient acceptance and sender reuse. No production route, UI, schema, E2EE or product behavior changed.

Exact PR documentation head [`1d8e73b`](https://github.com/apexstudying-cmd/prepza/commit/1d8e73b43b2ea302403b00f0490ccce07abb41d8) includes that test change. Its 18 associated pull-request workflows are terminal: **17 PASS, 1 SKIPPED**. StudyHub Library Flow [48485163405](https://github.com/apexstudying-cmd/prepza/actions/runs/48485163405) was skipped by path condition and is not counted as a pass. Release Browser/Cross-System Regression [48485163256](https://github.com/apexstudying-cmd/prepza/actions/runs/48485163256) PASS; Backend Shared Extension Contract [48485163254](https://github.com/apexstudying-cmd/prepza/actions/runs/48485163254) PASS; Frontend Build [48485163243](https://github.com/apexstudying-cmd/prepza/actions/runs/48485163243) PASS; PostgreSQL Backup Restore [48485163401](https://github.com/apexstudying-cmd/prepza/actions/runs/48485163401) PASS. The Release Browser job runs the disposable PostgreSQL real-world QA suite, so the new assertion is covered on this descendant exact head.

The earlier NOT_TESTED note described the state when the 3864539 test commit was first inspected before its descendant CI ran. It is superseded by this exact-head evidence. No separate local execution was performed in this run. The chat-request lifecycle still needs recipient decline/delete, CSRF/unauthorized and route-registration dependency coverage before extraction. Release remains BLOCKED.

Next: cover recipient decline/delete, CSRF and route-registration dependency contracts with executable runtime tests before extracting the request lifecycle. Keep send/edit/delete, E2EE, attachments and realtime dispatch outside that extraction until their transaction and idempotency contracts are covered.


## 2026-12-11 — exact PR-head verification reconciliation

PR #79 remains the sole open integration PR, draft and unmerged, targeting main at 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3. Current head: ce547af35c736e40cc0ff34287b25cff5c445ced. GitHub Actions returned 18 pull-request workflow runs for this exact SHA: 17 succeeded and one path-conditioned StudyHub Library Flow was skipped (not counted as PASS). Release Browser/Cross-System Regression [48550895292](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895292), Backend Shared Extension [48550895289](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895289), Frontend Build [48550895178](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895178), PostgreSQL Backup Restore [48550895100](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895100), E2EE Security [48550895267](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895267), E2EE Chat [48550895071](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895071), AI generation architecture [48550895070](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895070), AI economics [48550895312](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895312), B2B contract [48550895202](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895202), Student Frontend Contract [48550895470](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895470), Admin Route Contract [48550895111](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895111), Academic Catalog Route Contract [48550895142](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895142), Prepza control API [48550895087](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895087), Student contract validation [48550895157](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895157), Study Hub Runtime Regression [48550895217](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895217), Kokoro GPU worker validation [48550895174](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895174), and Study navigation polish [48550895063](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895063) succeeded. StudyHub Library Flow [48550895171](https://github.com/apexstudying-cmd/prepza/actions/runs/48550895171) was skipped by its path condition. The PR workflow inventory is complete and terminal; the push-event query returned no runs. These are CI results on the exact PR head, not provider staging or production evidence.

The previous tracker/release-ledger snapshot at 1d8e73b is superseded for CI status by this exact-head inventory. This verification reconciliation does not close remaining architecture boundaries or release gates. Release remains BLOCKED. No merge, production change, provider transaction, paid service or deployment occurred.

## 2026-12-11 — exact PR-head verification and QA ledger reconciliation

PR #79 remains the sole open integration PR, draft and unmerged, targeting main at 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3. Exact head: 233dc47d57bbf75035f1aecac5b58de8365f0625. The open-PR search returned only PR #79. The exact-head pull-request workflow inventory contains 18 terminal runs: 17 PASS and one SKIPPED (StudyHub Library Flow, skipped by path condition and not counted as a pass). There are no failed or in-progress runs in this inventory.

Exact-head evidence:
- Release Browser / Cross-System Regression [48730875457](https://github.com/apexstudying-cmd/prepza/actions/runs/48730875457): PASS. The responsive/offline/cross-system release job completed successfully, including the Study Hub offline material and podcast Blob replay checks; responsive screenshots artifact [16494519658](https://github.com/apexstudying-cmd/prepza/actions/runs/48730875457/artifacts/16494519658).
- Backend Shared Extension [48730875472](https://github.com/apexstudying-cmd/prepza/actions/runs/48730875472): PASS — 115 tests passed, 13 warnings.
- Frontend Build [48730875437](https://github.com/apexstudying-cmd/prepza/actions/runs/48730875437): PASS — TypeScript check, production Vite build, offline/calling architecture audits, PWA delivery and launch-wiring audit passed.
- PostgreSQL Backup Restore [48730875482](https://github.com/apexstudying-cmd/prepza/actions/runs/48730875482): PASS — disposable PostgreSQL 17 custom dump/restore and existing-database upgrade/data-preservation jobs both succeeded.
- E2EE Chat [48730875573](https://github.com/apexstudying-cmd/prepza/actions/runs/48730875573), E2EE Security [48730875517](https://github.com/apexstudying-cmd/prepza/actions/runs/48730875517), B2B [48730875490](https://github.com/apexstudying-cmd/prepza/actions/runs/48730875490), AI generation [48730875486](https://github.com/apexstudying-cmd/prepza/actions/runs/48730875486), AI economics [48730875514](https://github.com/apexstudying-cmd/prepza/actions/runs/48730875514), admin/student/academic contracts and the remaining triggered workflows: PASS.
- StudyHub Library Flow [48730875436](https://github.com/apexstudying-cmd/prepza/actions/runs/48730875436): SKIPPED by path condition; not counted as PASS.

The release ledger and supporting trackers previously stopped at documentation head ce547af, while the current branch had advanced to 233dc47d57bbf75035f1aecac5b58de8365f0625. This entry reconciles the exact-head evidence. The existing requester-side decline rejection assertion from application/test commit 3864539 is included in this descendant head and covered by the successful Release Browser disposable-PostgreSQL suite; no separate local test run was performed. This closes that assertion's earlier NOT_TESTED state, but does not close the broader chat-request lifecycle: recipient decline/delete, CSRF cases and route-registration dependency contracts remain to be characterized before extraction. No production code, UI, navigation, schema, E2EE, billing or product behavior changed in this reconciliation.

Architecture remains IN_PROGRESS and release remains BLOCKED. Provider staging, missing Paystack ambassador-transfer implementation/money-state semantics, native page-text migration/backfill and human-reviewed citations, external Sentry delivery/request-ID propagation, independent B2B viewability, human UX sign-off, performance and deployment readiness remain open. No production data, live provider, paid service, payout, merge or deployment was used.


## 2026-12-12 — exact PR-head verification

Updated 2026-12-12 against exact PR #79 head 51024396efc4084b12e7bf9f973dbfaba5ceea43. GitHub pull_request inventory: 18 terminal workflows, 17 PASS and one path-conditioned StudyHub Library Flow SKIPPED; zero failures or in-progress runs. Release Browser 48786375611, Backend Shared Extension 48786375534, Frontend Build 48786375662, PostgreSQL Backup Restore 48786375760, E2EE Chat 48786375551 and E2EE Security 48786375526 succeeded. This head is a QA-ledger reconciliation commit; no new application test execution was added by it. Architecture remains IN_PROGRESS and release BLOCKED. Outstanding: recipient decline/delete, CSRF and chat route dependency coverage; safe provider checks; Paystack transfer semantics; page-text/index backfill and human citation review; external monitoring delivery; independent B2B viewability; human UX sign-off; performance and deployment readiness. No production/provider operations occurred.


## 2026-12-12 — current exact-head inventory reconciliation

Rechecked repository state before this update. Main remains `7922fa0d27fb275382e9fa4f46bfe4f242acdcf3`; PR #79 is the only open PR, remains draft/unmerged, and targets main. The current PR head before this documentation update was `1696bd759069b5df56a336c3bf631cfeafe4a3bf`. Its parent `d42a3820a3247fb5f13dbd57b1ed7626644e568f` and the preceding QA record identify application/test head `51024396efc4084b12e7bf9f973dbfaba5ceea43`; intervening commits are documentation-only.

The exact application/test-head pull_request inventory on `51024396` contains 18 terminal runs: 17 PASS, one path-conditioned StudyHub Library Flow SKIPPED, zero failures and zero in-progress runs. Key checks: Release Browser 48786375611 PASS; Backend Shared Extension 48786375534 PASS; Frontend Build 48786375662 PASS; PostgreSQL Backup Restore 48786375760 PASS; E2EE Chat 48786375551 PASS; E2EE Security 48786375526 PASS. This verifies the application/test head, not external providers or production. The current documentation head `1696bd7` itself has not received a distinct workflow rerun; its status is NOT_TESTED as a separate head. No local test command was run in this documentation reconciliation.

The earlier ledger's 51024396 entry remains the application/test evidence; this note supersedes its stale statement that 51024396 was the current PR head. Architecture remains IN_PROGRESS and release BLOCKED. Recipient decline/delete, CSRF and chat route dependency contracts remain uncharacterized; Paystack transfer semantics and provider staging, page-text/index backfill and human citation review, external monitoring delivery, independent B2B viewability, human UX sign-off, performance and deployment readiness remain open. No production code, UI, navigation, schema, provider transaction, paid service, production data, merge or deployment changed.

## 2026-12-14 — next verification step

PR #79 code/test commit 306c4aa adds recipient-side pending-request decline coverage with CSRF rejection, outsider denial, request persistence after rejected attempts, terminal deletion, list cleanup and replay rejection. Exact-head workflow status at the time of this record: NOT_TESTED (GitHub returned no pull-request runs immediately after push). Run the disposable PostgreSQL Release Browser suite and Backend Shared Extension contract on this exact head before extracting the request lifecycle. Keep PR #79 draft/unmerged and release BLOCKED.


## 2026-12-14 — recipient decline/CSRF regression verified on exact PR head

The application/test commit [306c4aa](https://github.com/apexstudying-cmd/prepza/commit/306c4aa7dea65d2884a4341a9fbcd3befdda718b) adds `test_recipient_can_decline_pending_message_request_and_csrf_is_enforced`. It covers an isolated sender, addressed recipient and outsider; missing-CSRF rejection (403); outsider denial (404); request persistence after rejected attempts; recipient decline (200); conversation deletion and empty request/chat lists; and repeated-decline rejection (404). No production handler or behavior changed.

The current PR #79 head [049aca2](https://github.com/apexstudying-cmd/prepza/commit/049aca217af478b462b69b4c8f86d12d6149aa16) is documentation-only on top of that test commit. Its exact `pull_request` workflow inventory has 18 completed runs: **17 PASS, 1 SKIPPED, 0 FAIL, 0 in progress**. StudyHub Library Flow [49230499109](https://github.com/apexstudying-cmd/prepza/actions/runs/49230499109) was skipped by its path condition and is not counted as a pass. Release Browser [49230499028](https://github.com/apexstudying-cmd/prepza/actions/runs/49230499028) passed the disposable PostgreSQL/Redis migration, responsive browser, Shop, B2B, full PostgreSQL QA and online/offline journey steps. Backend Shared Extension [49230499002](https://github.com/apexstudying-cmd/prepza/actions/runs/49230499002), Frontend Build [49230499092](https://github.com/apexstudying-cmd/prepza/actions/runs/49230499092), and PostgreSQL Backup Restore [49230499124](https://github.com/apexstudying-cmd/prepza/actions/runs/49230499124) also passed. This verifies the exact current PR head; the new decline test is included from its code/test ancestor 306c4aa. No separate local command was run.

The decline/CSRF test is now CI-verified, but the request lifecycle is **not ready for extraction**: route-registry dependency forwarding/order and remaining delete/authorization contracts still need focused characterization. Architecture remains IN_PROGRESS; release remains BLOCKED by the other listed gates. No production data, live provider, payout, paid service, merge or deployment was used.


## 2026-12-17 — exact live PR-head verification

2026-12-17: Live GitHub verification on exact PR #79 head 3027161e3ba592127ef8803ac61e836dd7c06c58. Pull-request workflow inventory: 18 completed runs; 17 success, 1 skipped (StudyHub Library Flow path condition), 0 failures, 0 in progress. PASS runs: AI economics validation https://github.com/apexstudying-cmd/prepza/actions/runs/49795073630; Student contract validation https://github.com/apexstudying-cmd/prepza/actions/runs/49795073604; E2EE Security Regression https://github.com/apexstudying-cmd/prepza/actions/runs/49795073582; B2B contract validation https://github.com/apexstudying-cmd/prepza/actions/runs/49795073673; Release Browser and Cross-System Regression https://github.com/apexstudying-cmd/prepza/actions/runs/49795073670; AI generation architecture https://github.com/apexstudying-cmd/prepza/actions/runs/49795073701; Prepza control API https://github.com/apexstudying-cmd/prepza/actions/runs/49795073777; Study navigation polish https://github.com/apexstudying-cmd/prepza/actions/runs/49795073566; Student Frontend Contract https://github.com/apexstudying-cmd/prepza/actions/runs/49795073640; PostgreSQL Backup Restore Rehearsal https://github.com/apexstudying-cmd/prepza/actions/runs/49795074380; Frontend Build https://github.com/apexstudying-cmd/prepza/actions/runs/49795073570; Study Hub Runtime Regression https://github.com/apexstudying-cmd/prepza/actions/runs/49795073793; E2EE Chat Validation https://github.com/apexstudying-cmd/prepza/actions/runs/49795073655; Kokoro GPU worker validation https://github.com/apexstudying-cmd/prepza/actions/runs/49795073564; Admin Route Contract https://github.com/apexstudying-cmd/prepza/actions/runs/49795073573; Backend Academic Catalog Route Contract https://github.com/apexstudying-cmd/prepza/actions/runs/49795073619; Backend Shared Extension Contract https://github.com/apexstudying-cmd/prepza/actions/runs/49795073741. StudyHub Library Flow https://github.com/apexstudying-cmd/prepza/actions/runs/49795073742 was SKIPPED, not PASS. PR #79 remains the sole open PR, draft and unmerged, targeting main at 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3. No local test command was run in this evidence reconciliation; this is GitHub Actions evidence only. Architecture remains IN_PROGRESS and release remains BLOCKED. No production data, live provider transaction, payout, paid service, merge or deployment occurred.

Next: inspect the Paystack webhook/transfer references and remaining base-chat dependencies before selecting one bounded runtime-contract change. Do not invent transfer state transitions or move coupled message-send/E2EE/attachment/realtime behavior.


## 2026-12-18 — exact live PR-head verification and release-ledger reconciliation

2026-12-18: Live GitHub verification on exact PR #79 head 3b88e6b80557a7d9d79abde20131adffacf17981. Pull-request workflow inventory: 18 completed runs; 17 success, 1 skipped (StudyHub Library Flow path condition), 0 failures, 0 in progress. PASS run links: Release Browser and Cross-System Regression https://github.com/apexstudying-cmd/prepza/actions/runs/50050003945; Prepza control API https://github.com/apexstudying-cmd/prepza/actions/runs/50050003905; AI generation architecture https://github.com/apexstudying-cmd/prepza/actions/runs/50050004051; PostgreSQL Backup Restore Rehearsal https://github.com/apexstudying-cmd/prepza/actions/runs/50050003950; Frontend Build https://github.com/apexstudying-cmd/prepza/actions/runs/50050003895; Study Hub Runtime Regression https://github.com/apexstudying-cmd/prepza/actions/runs/50050003844; Backend Academic Catalog Route Contract https://github.com/apexstudying-cmd/prepza/actions/runs/50050003938; Admin Route Contract https://github.com/apexstudying-cmd/prepza/actions/runs/50050003971; Kokoro GPU worker validation https://github.com/apexstudying-cmd/prepza/actions/runs/50050003935; E2EE Security Regression https://github.com/apexstudying-cmd/prepza/actions/runs/50050003847; Backend Shared Extension Contract https://github.com/apexstudying-cmd/prepza/actions/runs/50050003941; Student contract validation https://github.com/apexstudying-cmd/prepza/actions/runs/50050003891; AI economics validation https://github.com/apexstudying-cmd/prepza/actions/runs/50050003900; Student Frontend Contract https://github.com/apexstudying-cmd/prepza/actions/runs/50050003936; Study navigation polish https://github.com/apexstudying-cmd/prepza/actions/runs/50050003980; B2B contract validation https://github.com/apexstudying-cmd/prepza/actions/runs/50050004008; E2EE Chat Validation https://github.com/apexstudying-cmd/prepza/actions/runs/50050004226. StudyHub Library Flow https://github.com/apexstudying-cmd/prepza/actions/runs/50050004035 was SKIPPED, not PASS. PR #79 is the sole open PR, draft and unmerged, targeting main at 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3. The six commits after previously documented code/test head 3027161 are documentation-only; compare confirms only qa/release_status.json, docs/NEXT_STEPS.md, docs/qa/actualtest.md, docs/qa/notes.md and docs/architecture/CHAT_WRITE_EXTRACTION_MAP.md changed. Thus this is exact-head GitHub Actions evidence for a documentation-only descendant, not new application-code test coverage. No local tests were run. Architecture remains IN_PROGRESS and release remains BLOCKED. No production data, live provider transaction, payout, paid service, merge or deployment occurred.

The live PR head advanced six commits beyond the prior 2026-12-17 evidence snapshot. A GitHub compare from 3027161e3ba592127ef8803ac61e836dd7c06c58 to this head confirms all six commits are documentation-only; no application source or tests changed in that interval. The 17 successful workflows therefore provide exact-head CI evidence for the unchanged application code plus its documentation descendant, not additional runtime coverage. No separate local test command was run.

The architecture extraction remains IN_PROGRESS. The PR body still identifies remaining Paystack webhook/transfer characterization, absent ambassador transfer helper definitions and money-state semantics, and remaining document/generation/base-chat boundaries. External provider staging, page-text/index invalidation and human citation review, external monitoring delivery/request-ID propagation, independent B2B viewability, human Shop/Home/PWA sign-off, performance and deployment readiness remain open. Keep PR #79 draft and unmerged. No production or provider operation was performed.


## 2026-12-19 — bounded message-request extraction

- [x] Isolate only pending 1:1 request listing, accept and decline in `message_request_routes.py`; keep chat creation, message writes, E2EE, attachments and realtime outside.
- [x] Pass dependencies explicitly through `route_registry.py` and preserve the original registration position before `GET /chats`.
- [x] Add route-registry forwarding and URL-map contract tests; include the module in Backend Shared Extension compile/path filters.
- [ ] Verify the new code with a successful local/backend contract run and exact-head GitHub Actions. The current GitHub runs failed immediately without accessible job logs, so this boundary is NOT VERIFIED and must not be merged yet.
- [ ] Continue only after verification; then inspect remaining document/generation boundaries and stop expanding architecture once release-critical behavior is covered.


## 2026-12-20 — message-request extraction and exact-head workflow interruption

Live GitHub state: PR #79 remains the only open PR, draft and unmerged, targeting main at 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3. Current head is 7b05fda056db531141fe6bf971b244952a3d2380. The latest code/test ancestor is 91f819af78b6f876680dbb4ca62a09c4ef7e60f3; the current head commit is documentation-only and records the extraction verification limitation.

Source inspection confirms the narrow extraction is present: message_request_routes.py owns only GET /message-requests, POST /chats/<id>/accept-request and POST /chats/<id>/decline-request. route_registry.py forwards db, Conversation, ConversationParticipant, User, Message, require_csrf, display_name, active_participant and datetime. app.py registers it at the former location before GET /chats. Chat creation, message writes, E2EE, attachments and realtime remain outside. The route-registry contract test verifies dependency identity, methods, paths, endpoints and ordering; the existing disposable-PostgreSQL suite covers request authorization/CSRF/decline lifecycle.

Exact pull_request workflow inventory for 7b05fda: 18 completed workflow records; 17 concluded failure and StudyHub Library Flow was skipped by its path condition. Inspection of Backend Shared Extension, Frontend Build, Release Browser and PostgreSQL Backup Restore job records returned no step list/log URL (steps=null); therefore the failures occurred before accessible test-step evidence. Do not interpret them as 17 code-test failures, but equally do not claim the extraction passed. Exact-head code/test verification is NOT_TESTED; workflow execution is FAILED/UNDIAGNOSED. The previous 8cc36e6 head had 17 successful workflows and one path-conditioned skip, but it predates this extraction and cannot verify it.

No local suite was run because no connected working-tree/runtime is available in this run. Do not merge. Next: restore actionable CI execution or run the focused backend/real-PostgreSQL tests in a working checkout, then rerun full exact-head CI. Architecture remains IN_PROGRESS; release remains BLOCKED. No production/provider/payment/deployment operation occurred.


## 2026-12-22 — current PR-head verification update

2026-12-22: Current PR #79 head d7cece8689e21347d2cc64bd263f9484cbd0dd03 is six documentation-only commits beyond 7b05fda056db531141fe6bf971b244952a3d2380; compare confirms only qa/release_status.json and four documentation files changed. PR #79 is the sole open PR, draft/unmerged, targeting main 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3. Exact pull_request inventory on d7cece: 18 workflows, 17 workflow-level failures, one path-conditioned StudyHub Library Flow skip. GitHub accepted rerun requests for all 17 failed workflow runs; rechecks showed retries also completed as failures. Representative latest-attempt jobs (Frontend Build, Backend Shared Extension, Release Browser, and both PostgreSQL restore jobs) returned no steps/log URL; job-log retrieval returned BlobNotFound/404. This is an Actions execution/diagnostic failure, not evidence that 17 application test suites ran and failed. Test-step results and root cause remain NOT_TESTED/UNDIAGNOSED. Do not claim the message-request extraction passes or merge. Source inspection confirms message_request_routes.py owns GET /message-requests and POST accept/decline, with explicit nine-dependency registration in route_registry.py and registry tests importing the registrar. Chat creation, message writes, E2EE, attachments and realtime remain outside. No local checkout/runtime is available, so no local tests were run. Architecture IN_PROGRESS; release BLOCKED. No provider, production-data, payment, paid-infrastructure, merge or deployment action occurred.


## 2026-12-30 — live exact-head release and architecture checkpoint

- [x] Re-inspect repository main, open PRs, PR #79 and exact-head GitHub Actions before making this documentation update. Main remains `7922fa0d27fb275382e9fa4f46bfe4f242acdcf3`; PR #79 is the sole open PR, remains draft/unmerged, and targets main.
- [x] Refresh `qa/release_status.json` against PR #79 head `d7a24b7484128a770dae0d23a09657b1f6eccb36`: 18 completed pull_request workflows, 17 PASS, 1 path-conditioned SKIPPED (StudyHub Library Flow), 0 FAIL and 0 in progress. The skip is not counted as a pass. Exact run inventory is recorded in the ledger.
- [x] Confirm the pending message-request routes are owned by `message_request_routes.py`, registered by `route_registry.py` and wired at the prior registration point in `app.py`. The current exact-head workflow suite passes; this is automated CI evidence, not live-provider or production verification.
- [ ] Continue with the next isolated base-chat lifecycle only after identifying a reproducible behavior gap and adding a runtime regression first. Keep chat creation, E2EE/message writes, attachments and realtime out of the request-only boundary.
- [ ] Keep Shop/provider sandbox checks, external monitoring, Home/PWA human sign-off, performance and hosting/deployment readiness open. No staging credentials, production host, monitoring delivery or deployment was verified in this checkpoint.

Release remains BLOCKED. No merge, deployment, paid service, live transaction or production-data change was performed.


## 2027-01-01 — exact current PR-head and release-ledger reconciliation

- [x] Re-inspected `main`, all open PRs, PR #79, its release documentation and exact-head GitHub Actions before editing. `main` remains `7922fa0d27fb275382e9fa4f46bfe4f242acdcf3`; PR #79 is the only open PR, remains draft/unmerged and targets `main`.
- [x] Reconciled `qa/release_status.json` from its stale `ac90d0f` verification reference to current PR head `43ab5a5452c9d5bf767412e14d231c1682d7d275`.
- [x] Exact `pull_request` workflow inventory on that head: 18 completed, 17 PASS, 1 SKIPPED (StudyHub Library Flow path condition), 0 FAIL, 0 in progress. The skip is not counted as PASS. Run IDs and the explicit distinction between workflow-level CI and local/provider/production verification are recorded in the ledger.
- [ ] Re-run relevant application tests on any subsequent application-code head; this checkpoint did not execute a local test suite and made no application-code changes.
- [ ] Continue to treat Shop marketplace verification as IN_PROGRESS, external provider verification as NOT_TESTED, HTTP observability as IN_PROGRESS and hosting/deployment as BLOCKED. Release remains BLOCKED; do not merge or deploy without user review and explicit authorization.

No application source, tests, UI, navigation, API contract, business rule, production data, provider state or deployment was changed in this documentation-only checkpoint.
