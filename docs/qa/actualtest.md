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

# Prepza — Actual QA Test Record

## Post-merge verification — 2026-10-31 (Social follow screen extraction)

[PR #64](https://github.com/apexstudying-cmd/prepza/pull/64) was squash-merged to `main` as `7b0e9301543beabc5dee02af2388983737bada5c`. Its application-code commit `b51e7c4623423bee92234ea4ff9a2dc3482e35b2` moves the existing `FollowListScreen` (followers/following modes) and `FollowRequestsScreen` into `frontend/src/screens/social/FollowScreens.tsx`. The shared `FollowListUser`, `FollowRequestItem`, and `MessageRequestItem` declarations move to `frontend/src/types/social.ts`; the Chats screen imports the same request type contracts.

- Direct comparison against the original `main` source confirms both screen component bodies are unchanged. Only module signatures, narrower navigation callback types, named exports, and the injected existing app-shell `EmptyState` prop differ.
- Route IDs `followers`, `following`, and `follow-requests` remain in `App.tsx`; route composition passes the same active profile IDs and callbacks.
- Existing API endpoint strings, HTTP methods, CSRF header, follow/unfollow state transitions, pending-request handling, request accept/decline behavior, loading/error states, navigation targets, and screen markup remain unchanged.
- The focused social module contract test was written before implementation; its structural assertions failed against the pre-extraction source as expected. The final test suite passed.
- No backend, database, authorization, product-rule, or persistence behavior was changed.

**Post-merge Frontend Build:** [run 41238821182](https://github.com/apexstudying-cmd/prepza/actions/runs/41238821182) passed on exact merge commit `7b0e9301543beabc5dee02af2388983737bada5c`.
- 35 frontend source-transform/module contract tests passed.
- 5 offline Library patch regression tests passed.
- TypeScript typecheck passed.
- Service-worker JavaScript validation passed.
- Vite production build and launch/architecture audits passed.

**Post-merge Release Browser and Cross-System Regression:** [run 41238821241](https://github.com/apexstudying-cmd/prepza/actions/runs/41238821241) passed on the same exact merge commit.
- Production app image built; disposable PostgreSQL and Redis started.
- Alembic migrations and controlled SQL migration ledger passed.
- Mobile and tablet responsive browser checks passed.
- B2B browser-to-ledger metering regression passed.
- Full disposable PostgreSQL QA suite: **98 passed, 0 failed** (3,536 warnings).
- Online/offline and generated-artifact browser journeys passed.
- Responsive screenshots uploaded and disposable services stopped.

Other same-commit workflows passed: Admin Route Contract, Student Contract, Student Frontend Contract, AI Economics, AI Generation Architecture, B2B Contract, E2EE Security, E2EE Chat, Chat UX Contract, Realtime Runtime Regression, Screen Loading Audit, Release QA Trace, Personal Streak Runtime Regression, Shop Marketplace Contract, and Kokoro GPU worker validation. StudyHub Library Flow was skipped by its workflow conditions; no claim is made that this separate workflow ran.

These tests do not certify live Paystack, SES, OpenAI, R2, or GPU provider behavior, and do not clear unrelated product release gates.


## Pull-request verification — 2026-11-05 (Login screen extraction, PR #65)

[PR #65](https://github.com/apexstudying-cmd/prepza/pull/65) extracts the existing Login screen from `frontend/src/App.tsx` into `frontend/src/screens/auth/LoginScreen.tsx`. The PR's source comparison reports the existing 86-line component body as byte-for-byte unchanged after normalizing only the default-export declaration and narrowing the `setScreen` callback type to the three destinations the screen already uses. Existing sign-in and resend-verification API calls, request payloads, Google OAuth navigation, local state, error handling, UI markup, and route destinations are retained.

- **Frontend Build:** [run 41241016697](https://github.com/apexstudying-cmd/prepza/actions/runs/41241016697) passed. Steps include source-transform/module contract tests, offline Library regression, functional wiring and ORM/schema drift audits, TypeScript typecheck, service-worker validation, and the production build.
- **Student Frontend Contract:** [run 41241016700](https://github.com/apexstudying-cmd/prepza/actions/runs/41241016700) passed. Chat UI, Morio identity, StudyHub offline storage, and student screen end-to-end contracts passed.
- **Release Browser/Cross-System Regression:** [run 41241016614](https://github.com/apexstudying-cmd/prepza/actions/runs/41241016614) passed. The job built the production image, started disposable PostgreSQL/Redis, applied Alembic migrations and the controlled SQL migration ledger, ran mobile/tablet responsive browser checks, B2B browser-to-ledger metering regression, the full disposable PostgreSQL QA suite, and online/offline generated-artifact browser journeys.
- The PR description reports E2EE Security, Student Contract, Admin Route, B2B Contract, AI Economics, AI Generation Architecture, Study Navigation, and Prepza Control API workflows passed. StudyHub Library Flow was skipped by its workflow conditions and is not represented as a pass here.

**Scope limitation:** These checks provide evidence for the tested PR paths; they do not establish that every Prepza screen is fully covered, that the whole architecture refactor is complete, or that live Paystack, SES, OpenAI, R2, or GPU providers have been verified. PR #65 was still marked draft at the time of this record; no merge is claimed.

## Post-merge record — 2026-11-05 (Login screen extraction, PR #65)

PR #65 was marked ready after review and squash-merged to `main` as `222b4011c40ddadaae3bdcf331022b79a78f5926`. The documentation-complete PR head was `99583ad6ca22031031a86e069764d71609aed0dd`.

- [Frontend Build run 42000088490](https://github.com/apexstudying-cmd/prepza/actions/runs/42000088490): passed.
- [Student Frontend Contract run 42000088582](https://github.com/apexstudying-cmd/prepza/actions/runs/42000088582): passed.
- [E2EE Security Regression run 42000088501](https://github.com/apexstudying-cmd/prepza/actions/runs/42000088501), [E2EE Chat Validation run 42000088459](https://github.com/apexstudying-cmd/prepza/actions/runs/42000088459), [Admin Route Contract run 42000088625](https://github.com/apexstudying-cmd/prepza/actions/runs/42000088625), [Prepza Control API run 42000088465](https://github.com/apexstudying-cmd/prepza/actions/runs/42000088465), [B2B Contract run 42000088552](https://github.com/apexstudying-cmd/prepza/actions/runs/42000088552), [Student Contract run 42000088628](https://github.com/apexstudying-cmd/prepza/actions/runs/42000088628), [Study Navigation run 42000088583](https://github.com/apexstudying-cmd/prepza/actions/runs/42000088583), [AI Economics run 42000088554](https://github.com/apexstudying-cmd/prepza/actions/runs/42000088554), and [AI Generation Architecture run 42000088598](https://github.com/apexstudying-cmd/prepza/actions/runs/42000088598): passed.
- [Release Browser/Cross-System Regression run 42000088464](https://github.com/apexstudying-cmd/prepza/actions/runs/42000088464): passed production image build, disposable PostgreSQL/Redis, Alembic migrations, controlled SQL migration ledger, mobile/tablet responsive browser checks, B2B browser-to-ledger regression, full disposable PostgreSQL QA, online/offline generated-artifact browser journeys, screenshot artifact upload, and cleanup.
- [StudyHub Library Flow run 42000088504](https://github.com/apexstudying-cmd/prepza/actions/runs/42000088504) was skipped by workflow conditions; it is not a pass.

The CI checks above ran on the PR head immediately before squash merge, not on the new squash-merge SHA itself. They cover the Login extraction and the workflows named; they do not complete the remaining frontend/backend architecture refactor or certify live third-party provider behavior.


## 2026-11-05 — authentication flow extraction (PR #66)

PR #66 moved ForgotPasswordScreen, ResetPasswordScreen, VerifyConfirmScreen, SignupScreen, and CheckEmailScreen into frontend/src/screens/auth/AuthScreens.tsx. The original component bodies were compared against the previous main source and preserved byte-for-byte after normalizing only export declarations and narrowed navigation callback types. Route IDs remain in App.tsx.

The first frontend CI run exposed that tools/apply_unique_usernames.py still expected Signup markup inline in App.tsx. The transform was corrected to target the extracted module when present while retaining the legacy inline fallback; dedicated tests cover both ownership modes and idempotence. The Morio identity contract was also updated to count brand marks in the new auth module.

Evidence on PR head 9e7ce5aafd4fc4ef347f018e25ca40ce626a3f0a: Frontend Build [42001807537](https://github.com/apexstudying-cmd/prepza/actions/runs/42001807537), Student Frontend Contract [42001807515](https://github.com/apexstudying-cmd/prepza/actions/runs/42001807515), and Release Browser/Cross-System Regression [42001807738](https://github.com/apexstudying-cmd/prepza/actions/runs/42001807738) passed. PR #66 was squash-merged as 29b582b6ca9e47b8a0cd725673c6be76b71358a1. The full release run passed production image build, disposable PostgreSQL migrations/ledger, responsive browser checks, B2B browser-to-ledger regression, full disposable PostgreSQL QA, and online/offline generated-artifact browser journeys. StudyHub Library Flow was skipped by workflow conditions and is not counted as passing.

## 2026-11-05 — Chat Options extraction (PR #67; verified and merged)

PR #67 moves the existing ChatOptionsScreen into frontend/src/screens/chat/ChatOptionsScreen.tsx, moves MessageAttachmentData, ChatMessageData, and ChatDetail to frontend/src/types/chat.ts, and extracts the existing Avi avatar primitive to frontend/src/ui/Avi.tsx so the screen no longer depends on an undeclared app-shell component. The original 331-line screen body compares byte-for-byte after normalizing the module signature and two explicit dependency injections. CI initially exposed the implicit Avi dependency; it has now been extracted as the same visual component. Verification passed on tested code head d19403803c3d8c851af2fbb6df5c8c8e6d73dcfc. Frontend Build [42003751611](https://github.com/apexstudying-cmd/prepza/actions/runs/42003751611) passed 50 source/module tests, 5 offline Library tests, TypeScript, production Vite build, functional wiring, offline/calling architecture, and launch-wiring audits. Student Frontend Contract [42003751434](https://github.com/apexstudying-cmd/prepza/actions/runs/42003751434), Student Contract [42003751659](https://github.com/apexstudying-cmd/prepza/actions/runs/42003751659), E2EE Security [42003751463](https://github.com/apexstudying-cmd/prepza/actions/runs/42003751463), E2EE Chat [42003751612](https://github.com/apexstudying-cmd/prepza/actions/runs/42003751612), B2B Contract [42003751503](https://github.com/apexstudying-cmd/prepza/actions/runs/42003751503), AI Economics [42003751473](https://github.com/apexstudying-cmd/prepza/actions/runs/42003751473), AI Generation Architecture [42003751575](https://github.com/apexstudying-cmd/prepza/actions/runs/42003751575), Admin Route Contract [42003751456](https://github.com/apexstudying-cmd/prepza/actions/runs/42003751456), Study Navigation [42003751472](https://github.com/apexstudying-cmd/prepza/actions/runs/42003751472), Prepza Control API [42003751592](https://github.com/apexstudying-cmd/prepza/actions/runs/42003751592), and Release Browser/Cross-System Regression [42003751401](https://github.com/apexstudying-cmd/prepza/actions/runs/42003751401) passed. The release run passed production image build, disposable PostgreSQL/Redis, Alembic migrations and SQL ledger, mobile/tablet browser checks, B2B browser-to-ledger regression, full disposable PostgreSQL QA, online/offline generated-artifact journeys, screenshot upload, and cleanup. StudyHub Library Flow [42003751683](https://github.com/apexstudying-cmd/prepza/actions/runs/42003751683) was skipped by workflow conditions and is not counted as passing. Documentation-only commits followed the tested code head; no application code changed after the tested head. PR #67 was squash-merged to main as 62cdf80f2652746593b58f131c939f95442b0446.


## 2026-11-05 — XP Progress screen extraction (PR #68)

PR #68 moves the active XPProgressScreen from frontend/src/App.tsx to frontend/src/screens/gamification/ProgressScreens.tsx. XP response types now live in frontend/src/types/gamification.ts. The existing formatStudyTime helper is moved unchanged to frontend/src/lib/studyTime.ts because the Profile screen still uses it. The original 141-line XP component body and formatter were compared byte-for-byte with the prior main source after normalizing only the export and narrower navigation callback type.

- Frontend Build [run 42006708377](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708377): passed 53 source/module tests, 5 offline Library tests, functional wiring audit, ORM/schema drift audit, TypeScript, service-worker JavaScript validation, and production build.
- Student Frontend Contract [run 42006708434](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708434), Student Contract [run 42006708489](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708489), Admin Route Contract [run 42006708384](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708384), B2B Contract [run 42006708298](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708298), AI Economics [run 42006708562](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708562), AI Generation Architecture [run 42006708657](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708657), E2EE Security [run 42006708772](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708772), E2EE Chat [run 42006708473](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708473), Study Navigation [run 42006708393](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708393), and Prepza Control API [run 42006708504](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708504): passed.
- Release Browser/Cross-System Regression [run 42006708497](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708497): passed production image build, disposable PostgreSQL/Redis, Alembic migrations and SQL ledger, responsive mobile/tablet checks, B2B browser-to-ledger regression, full disposable PostgreSQL QA (98 passed), online/offline Study Hub and generated-artifact browser journeys, screenshot upload, and cleanup.
- StudyHub Library Flow [run 42006708366](https://github.com/apexstudying-cmd/prepza/actions/runs/42006708366) was skipped by workflow conditions and is not represented as a pass.

Route audit: the existing study-streak and time-studied route cases render StudyActivityScreen. The older inline StudyStreakScreen and TimeStudiedScreen declarations were left in App.tsx and were not reconnected or deleted. The XP route remains unchanged. These checks do not claim full frontend refactor completion or live third-party provider verification.


### Post-merge status — PR #68

PR #68 was squash-merged to main as 74dcebce5dd05ad08b5e3d77007cc5205f0b7bc0. The tested application-code head was cc665bce25bb570abe659d33e675b5f8acba690a; subsequent commits in the PR changed documentation only. The verified XP Progress screen extraction is now on main. The CI evidence above is from the exact tested PR head; no separate post-merge workflow run is claimed here.


## 2026-11-05 — backend shared-extension boundary (PR #70; pending verification)

The first backend refactor slice creates `extensions.py` with one shared SQLAlchemy extension and explicit `init_extensions(app)`. `app.py` imports and initializes that object after setting its existing configuration, so existing `from app import db` consumers retain their public import path. `db_runtime.py` no longer monkey-patches SQLAlchemy's constructor; the existing PostgreSQL pool defaults and SQLite/missing-URI behavior are retained.

Focused contract tests and a dedicated CI workflow were added for extension initialization and configuration precedence. Backend Shared Extension Contract [run 42010022947](https://github.com/apexstudying-cmd/prepza/actions/runs/42010022947) passed all six focused tests and compilation. Release Browser/Cross-System Regression [run 42010022682](https://github.com/apexstudying-cmd/prepza/actions/runs/42010022682) passed production image, disposable database/migrations, responsive browser checks, B2B metering, full PostgreSQL QA, online/offline generated-artifact journeys, screenshot upload, and cleanup. StudyHub Library Flow was skipped by workflow conditions and is not counted as a pass. This change does not move models/routes, alter schema, or introduce an app factory.


Focused verification update: Backend Shared Extension Contract [run 42010022947](https://github.com/apexstudying-cmd/prepza/actions/runs/42010022947) passed on the application-code head `606481cc09f0db8ed945533cff38e0f39b3ac938`, including dependency installation, Python compilation, and all six focused contract tests. The first attempt [run 42009691957](https://github.com/apexstudying-cmd/prepza/actions/runs/42009691957) failed because the focused test environment omitted the PostgreSQL DBAPI driver; the workflow was corrected to install the pinned `psycopg2-binary` dependency. Full Release Browser/Cross-System Regression [run 42010022682](https://github.com/apexstudying-cmd/prepza/actions/runs/42010022682) remains in progress; PR #70 is not ready to merge until it passes.


PR #70 verification is complete. The exact application source was tested by the focused extension workflow and full release regression; subsequent branch changes were documentation-only. The first focused attempt omitted the PostgreSQL DBAPI driver, which was added to the workflow before the passing rerun.


### Post-merge status — PR #70

PR #70 was squash-merged to main as 907658079a63a61439b42ea7de33d46ca31d0658. Backend Shared Extension Contract [42010022947] passed all six tests and compilation; Release Browser/Cross-System Regression [42010022682] passed production image, database/migrations, responsive browser, B2B metering, PostgreSQL QA, online/offline generated-artifact journeys, screenshot upload, and cleanup. StudyHub Library Flow was skipped by workflow conditions and is not counted as a pass. No separate post-merge workflow run is claimed.

## 2026-11-05 — Library and Notifications full-stack extraction (PR #69; verified and merged)

The existing Library extraction PR was consolidated with the active Notifications screen and its backend HTTP routes. The Notifications frontend module receives the existing app-shell EmptyState and delayed loading composition through props, retains the same state/cache/API/navigation contracts, and has its response type in `frontend/src/types/notifications.ts`. The backend's five existing notification handlers and serializer are moved to `notification_routes.py`, registered at the same app initialization location with explicit dependencies. The original 76-line UI body and 110-line backend handler block compare byte-for-byte after only module signatures and the documented UI/dependency injection/indentation changes.

The initial frontend-only combined PR head passed 65 source/module tests, 5 offline Library tests, typecheck and production build; its full Release Browser/Cross-System Regression passed 98/98 disposable PostgreSQL QA and online/offline browser journeys. That evidence predates the backend route extraction and is not counted as final-head verification. The branch is being reconciled with current main (including PR #70's shared SQLAlchemy extension); new Frontend Build, contract, and full release-browser evidence is required before merge.


## 2026-11-05 — Library and Notifications full-stack extraction (PR #69; final-head verification passed)

Tested application-code head: `0f61c64793cc32befb8ea22ba8ffedf68ef12412`, rebuilt on current main with PR #70's shared SQLAlchemy extension preserved. The active Library screen and Notifications screen are in feature-owned frontend modules. Notification response types live in `frontend/src/types/notifications.ts`; the five Flask notification handlers and serializer live in `notification_routes.py`. Existing UI route IDs, API URLs, methods, CSRF headers, module-level cache, optimistic state changes, route destinations, server-side authentication/ownership checks, endpoint names, response fields, and 24-hour announcement ordering were preserved. The original 76-line screen and 110-line backend route block compare byte-for-byte after the documented signature/prop injection and registrar indentation changes.

- Frontend Build [42014965585]: 69 source/module tests, 5 offline Library tests, functional wiring audit, ORM/schema drift audit, TypeScript, service-worker validation, and production build passed.
- Student Frontend [42014965317], Student Contract [42014965345], Admin Route [42014965329], E2EE Security [42014965431], E2EE Chat [42014965239], B2B [42014965382], AI Economics [42014965486], AI Generation Architecture [42014965230], Prepza Control API [42014965409], Study Navigation [42014965246], Study Hub Runtime [42014965289], and Backend Shared Extension Contract [42014965594] passed.
- Release Browser/Cross-System Regression [42014965433] passed production image, PostgreSQL/Redis, Alembic migrations and controlled SQL ledger, responsive mobile/tablet browser checks, B2B browser-to-ledger metering, 98/98 disposable PostgreSQL QA tests, online/offline Study Hub and generated-artifact journeys, screenshot upload, and service cleanup.
- StudyHub Library Flow [42014965411] was skipped by workflow conditions; it is not counted as a pass.

PR #69 was the single cohesive review for this Library + Notifications extraction and was squash-merged to main as `9a937eaca65f8995de5dc20cb3876577cc133445` after final-head checks passed. No live Paystack, SES, OpenAI, R2, or GPU provider check is implied.

## 2026-11-05 — Public academic catalog route extraction (PR #73)

The public university and program lookup handlers were moved from `app.py` to `academic_catalog_routes.py`. The registrar receives the existing Flask app and University/Program model classes explicitly; it does not import `app.py`. It registers the same paths and GET methods with the original Flask endpoint names `list_universities` and `list_programs`. The handler bodies compare byte-for-byte against the previous main source after removing the registrar indentation.

The focused route contract [42019950835](https://github.com/apexstudying-cmd/prepza/actions/runs/42019950835) passed Python compilation and all five tests. It validates active university/program filtering, alphabetical ordering, the existing missing/inactive-university 404 response, response JSON shapes, endpoint names, and route registration position.

On tested application-code head `55fbf1ce588c6650b5171bd4c752e10055614df7`, Student Frontend [42019950427], Admin Route [42019950566], B2B [42019950492], E2EE Security [42019950395], Study Navigation [42019950431], Prepza Control API [42019950757], AI Economics [42019950545], and Kokoro Python syntax [42019950385] passed.

Release Browser/Cross-System Regression [42019950561](https://github.com/apexstudying-cmd/prepza/actions/runs/42019950561) passed production image build, disposable PostgreSQL/Redis, Alembic migrations and the controlled SQL migration ledger, application startup, mobile/tablet responsive checks, B2B browser-to-ledger metering, 98/98 PostgreSQL QA tests, online/offline Study Hub and generated-artifact browser journeys, screenshot upload, and disposable service cleanup. This PR makes no schema, migration, permission, signup, or model changes. It extracts only two public read-only route handlers.

### Post-merge status — PR #73

PR #73 was squash-merged to `main` as `d57cfecde2c98b59eec867c70cca4270ed2b1e73`. The code tested on head `55fbf1ce588c6650b5171bd4c752e10055614df7` is the merged application code; the subsequent PR commits before merge only updated documentation. The focused contract and full release regression evidence above are from the tested code head. No separate post-merge workflow is claimed.

## 2026-11-05 — Academic catalog ORM model extraction (PR #74)

The existing `University` and `Program` SQLAlchemy class definitions were moved from `app.py` into `academic_models.py`. The module imports the shared `db` instance from `extensions.py`; `app.py` imports both names at the original declaration position after `User` and before `ContentItem`. This keeps the legacy `from app import University, Program` symbol exports while moving ownership. The original model class block (864 characters) was compared byte-for-byte against the extracted module definitions.

Focused model tests protect the shared metadata object, exact table names, column types/lengths/nullability, uniqueness/defaults, the Program foreign-key target, and app compatibility/declaration order. Backend Shared Extension Contract [42021795293](https://github.com/apexstudying-cmd/prepza/actions/runs/42021795293) passed py_compile and 10/10 tests (the six prior extension tests plus four new model tests).

On tested code head `f7c8ec327483f4d5170bfa0aa4ec60285d81574f`, Student Frontend [42021795416], Student Contract [42021795394], Admin Route [42021795332], B2B [42021795333], E2EE Security [42021795546], E2EE Chat [42021795286], Study Navigation [42021795308], Prepza Control API [42021795303], AI Economics [42021795374], AI Generation Architecture [42021795427], and Kokoro Python syntax [42021795321] passed.

Release Browser/Cross-System Regression [42021795474](https://github.com/apexstudying-cmd/prepza/actions/runs/42021795474) passed production image build, disposable PostgreSQL/Redis, Alembic migrations and controlled SQL ledger, app startup, mobile/tablet responsive checks, B2B browser-to-ledger metering, 98/98 PostgreSQL QA tests, online/offline Study Hub and generated-artifact browser journeys, screenshot upload, and cleanup. StudyHub Library Flow [42021795345](https://github.com/apexstudying-cmd/prepza/actions/runs/42021795345) was skipped by workflow conditions and is not represented as a pass.

No model schema or migration changed. At this tested source head, `app.py` has 57 inline `db.Model` declarations and `academic_models.py` owns two; both still register on the same 59-model metadata. Route ownership and all 156 route registrations are unchanged by this model-only slice.

### Post-merge status — PR #74

PR #74 was squash-merged to `main` as `6b82aba7bd7d167488c4a0e9921be6deb50a7648`. The code tested on head `f7c8ec327483f4d5170bfa0aa4ec60285d81574f` is the merged application source; the subsequent commits before merge changed documentation only. The focused 10-test backend extension/model contract and full release browser evidence above are from that tested source head. No separate post-merge workflow is claimed.


## 2026-11-05 — Morio AI Tutor screen extraction (PR #75)

The existing AITutorScreen is now owned by `frontend/src/screens/tutor/AITutorScreen.tsx`. The document picker and conversation UI, TutorMsg/PickableDoc contracts, and the module-scoped `AI_TUTOR_CACHE` moved together. The `ai-tutor` route and app-shell navigation callbacks remain unchanged. The shell-owned error and skeleton components are injected as typed props, so the screen does not import App.tsx or duplicate generic UI.

The original 183-line component body was compared directly with the previous main source. It is byte-for-byte identical after normalizing the export declaration, narrowing the screen callback to its existing `home` and `upload` destinations, and adding only the three existing app-shell components as props. No tutor API URL/method, CSRF header, JSON body, heartbeat cadence, rate-limit/budget message, document filtering rule, UI markup or state transition was intentionally changed.

Evidence on tested code head `f5f8afb34a8d74c742de4b4d33762ec882b05a81`:
- Frontend Build [42022943650](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943650) passed the source/module contracts, offline Library regression, functional wiring and ORM/schema audits, TypeScript, service-worker validation and production build.
- Student Frontend [42022943640](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943640), Student Contract [42022943669](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943669), Admin Route [42022943910](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943910), B2B [42022943975](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943975), E2EE Security [42022943817](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943817), E2EE Chat [42022943967](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943967), AI Economics [42022943628](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943628), AI Generation [42022943687](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943687), Study Navigation [42022943704](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943704), and Prepza Control API [42022943818](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943818) passed.
- Release Browser/Cross-System Regression [42022943630](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943630) passed the production image, disposable database/migration ledger, responsive browser checks, B2B ledger regression, 98/98 PostgreSQL QA, online/offline and generated-artifact journeys, screenshot upload, and cleanup.
- StudyHub Library Flow [42022943808](https://github.com/apexstudying-cmd/prepza/actions/runs/42022943808) was skipped by workflow conditions and is not counted as a pass.

The verification is scoped to the tested PR head; subsequent PR changes are documentation-only. This extraction does not complete the remaining chat, document study/reader, admin or app-navigation boundaries.


## 2026-11-05 — Splash and Edit Profile extraction (PR #77; current PR head)

The existing SplashScreen and EditProfileScreen component bodies were moved into their feature-owned modules. Direct source comparison against base main confirms both bodies are byte-for-byte identical after normalising only module exports, the explicit splash brandline prop, narrower navigation callback types, and the local EditProfileMe response contract. App.tsx now contains only the imports and route composition for these screens.

The Study Navigation prebuild transformer was updated for the new SplashScreen ownership boundary. The app shell supplies the offline-resume callback; SplashScreen does not import App.tsx or duplicate navigation-state parsing. The transform handles both inline legacy and extracted module modes and re-applies idempotently even when the existing marker is already present. The production-build verifier and workflow anchors now inspect the extracted module.

Frontend Build [42030603950](https://github.com/apexstudying-cmd/prepza/actions/runs/42030603950) passed 76 frontend source/module tests, 5 offline Library tests, TypeScript, service-worker validation, production Vite build, and architecture audits. Student Frontend [42030604065], Student Contract [42030603908], Admin Route [42030604002], B2B [42030603900], AI Generation [42030604051], AI Economics [42030604139], Prepza Control API [42030603917], E2EE Security [42030603959], and E2EE Chat [42030604078] passed.

The full Release Browser/Cross-System Regression [42030603969](https://github.com/apexstudying-cmd/prepza/actions/runs/42030603969) passed: production app image; disposable PostgreSQL/Redis; all 43 migration files and controlled SQL ledger; app startup; mobile/tablet responsive browser checks; B2B browser-to-ledger metering; 98/98 disposable PostgreSQL QA tests; online/offline Study Hub and generated-artifact journeys; screenshot upload; and cleanup. StudyHub Library Flow was skipped by workflow conditions and is not counted as passing. Subsequent PR commits update documentation only; no application source changed after the tested code head.

No API, authentication, authorization, database, product-rule, screen-design, or business-logic rewrite was included. The refactor remains incomplete: ChatDetail/Chats, DocumentStudy/Reader, AdminSection, generation flows, Podcast Player, Home/Explore and app-shell boundaries still require dependency mapping and behavior contracts.


### New Chat extraction follow-up — PR #77

NewChatScreen now lives in frontend/src/screens/chat/NewChatScreen.tsx (159 lines). App.tsx is 11,440 lines on this branch, down 413 lines from the original 11,853-line baseline. The moved component body was directly compared with base main and matched byte-for-byte after normalising only its module export and narrowed navigation callback type.

The added contract protects the existing 300 ms debounced student search and cleanup, direct chat create/reuse, group-name/member validation and creation, CSRF headers, selected participant state, and chat-detail navigation. The latest Frontend Build [42031983870] passed 78 source/module tests, 5 offline Library tests, TypeScript, service-worker validation, production build, and architecture audits. Student Frontend, Student Contract, Admin Route, B2B, AI, control API, E2EE Chat, and E2EE Security workflows passed on the same code head.

Full Release Browser/Cross-System Regression [42031984075](https://github.com/apexstudying-cmd/prepza/actions/runs/42031984075) passed on the New Chat code head: production app image, disposable PostgreSQL/Redis, all 43 migration files and controlled ledger, mobile/tablet browser checks, B2B browser-to-ledger metering, 98/98 disposable PostgreSQL QA tests, online/offline Study Hub lifecycle and generated-artifact journeys, screenshot upload, and cleanup. Subsequent PR commits update documentation only.


### Time Studied and Share Opportunity extractions — PR #77

TimeStudiedScreen is now in frontend/src/screens/gamification/TimeStudiedScreen.tsx (61 lines), and ShareOppForm is now in frontend/src/screens/opportunities/ShareOppForm.tsx (45 lines). Together these remove 94 lines from App.tsx. Both component bodies were compared directly against base main and are byte-for-byte identical after normalising only module exports and narrowed navigation callback types.

Focused contracts cover the existing day/week/month study-time selection, API loading and cancellation, formatted duration, profile navigation, opportunity form fields/category choices, controlled description, and existing back/post navigation. Frontend Build [42034151911](https://github.com/apexstudying-cmd/prepza/actions/runs/42034151911) and Release Browser/Cross-System Regression [42034151448](https://github.com/apexstudying-cmd/prepza/actions/runs/42034151448) are running against the latest code head; their results are pending.


### Student Profile extraction follow-up — PR #77

StudentProfileScreen and its PublicProfile/FollowSummary response types now live in frontend/src/screens/profile/StudentProfileScreen.tsx (164 lines). App.tsx is 11,286 lines on this branch, 567 fewer than the 11,853-line baseline. Direct comparison against base main confirms the component body is byte-for-byte identical after normalising only the module export and narrowed callback/back-screen types.

The new contract protects public-profile and follow-summary requests, privacy handling, follow/unfollow and pending states, direct chat creation, chat-options navigation, and the XP/follower/document/study-time summary. The existing App back-screen state was narrowed to the only two values actually used: chat-detail and chats.

Frontend Build [42033518073] passed 80 source/module tests, 5 offline Library tests, TypeScript, service-worker validation, production build, and architecture audits. Student Frontend, Student Contract, Admin Route, B2B, AI, Prepza Control API, and E2EE Chat workflows passed. Full Release Browser/Cross-System Regression [42033518119] and E2EE Security Regression [42033518226] were still running at the time of this note; their success is required before merge.


### Study Streak extraction — PR #77

StudyStreakScreen and its local streak response types are now in frontend/src/screens/gamification/StudyStreakScreen.tsx (214 lines), removing 205 lines from App.tsx. The moved component body was compared with base main and matched byte-for-byte after normalising only the module export and callback type. Focused contracts protect month-scoped /streak requests, cancellation, day selection, month navigation, milestone display, duration formatting, and both existing back/share destinations.

The previous CI pass exposed one missing callback destination in the earlier TimeStudiedScreen extraction: the existing share-sheet action had not been included in the narrowed callback type. That type and its test were corrected without changing the component body. Latest Frontend Build [42034876037](https://github.com/apexstudying-cmd/prepza/actions/runs/42034876037) passed on the corrected Study Streak code head: 86 frontend source/module contract tests, 5 offline Library tests, TypeScript, service-worker validation, production Vite build, architecture audits, and launch-wiring verification. Full Release Browser/Cross-System Regression [42034875673](https://github.com/apexstudying-cmd/prepza/actions/runs/42034875673) is still queued/in progress on that same application-code head; release verification remains pending.


### Profile screen extraction — PR #77

ProfileScreen now lives in frontend/src/screens/profile/ProfileScreen.tsx (179 lines), with its PROFILE_CACHE moved into the same feature module. Shared ProfileMe and HomeDocument contracts moved to frontend/src/types/profile.ts; GamificationSummary moved to frontend/src/types/gamification.ts. App.tsx retains route dispatch, the existing SkeletonProfile implementation and parent-owned state, passing the skeleton as a component prop.

The ProfileScreen component body was directly compared with base main and is byte-for-byte identical after normalising only its export, explicit SkeletonProfile prop and narrowed route callback type. Source contracts protect the /me, gamification, achievements, study-time, follow-request, saved-opportunity and documents requests; tab selection/cancellation; university/program lookup; cached profile state; and existing navigation. Frontend Build [42036291254](https://github.com/apexstudying-cmd/prepza/actions/runs/42036291254) passed on the ProfileScreen code head: 88 frontend source/module contract tests, 5 offline Library tests, TypeScript, service-worker validation, production build, architecture audits and launch-wiring verification. The first typecheck found that dynamic profile-card destinations were still cast to the App-local Screen type; these are now represented by a local ProfileScreenRoute union with the same destinations. Full Release Browser/Cross-System Regression [42036291297](https://github.com/apexstudying-cmd/prepza/actions/runs/42036291297) and remaining workflows are queued on this code head.


### Document Ready extraction — PR #77

DocReadyScreen now lives in frontend/src/screens/study/DocReadyScreen.tsx (73 lines). Its shared DocumentDetail response contract moved to frontend/src/types/documents.ts. App.tsx still owns the route and passes the existing TopBar component into the extracted module. The screen body was compared directly with base main and matches byte-for-byte after normalising only the module export, injected TopBar, and local route-union type. Source contracts protect the document details request, metadata display, error message, and all seven existing study/action destinations. Frontend Build [42036938429](https://github.com/apexstudying-cmd/prepza/actions/runs/42036938429) passed on code head 74b8fac: 90 frontend source/module contract tests, 5 offline Library tests, TypeScript, service-worker validation, production build, architecture audits and launch-wiring verification. Full Release Browser/Cross-System Regression [42036938563](https://github.com/apexstudying-cmd/prepza/actions/runs/42036938563) and remaining workflows are queued on this code head.


## 2026-11-09 — Consolidated public-shell route contract (PR #77; pre-verification snapshot)

The public shell route move from the former PR #76 branch has been applied to the consolidated frontend integration branch. `public_shell_routes.py` registers `/`, `/sw.js`, and `/health` with explicit dependencies; `app.py` retains the global Flask entry point and registers the module after `track_last_active` and before academic catalog routes. Added focused test-client contracts cover original paths/methods/endpoint names, index serving, service-worker MIME/cache headers, health SQL probe and safe sweep, limiter exemption, and the 503 failure response.

This paragraph records the state before final CI completed and is superseded by the exact-head verification closeout below. StudyHub Library Flow remains conditional; its skipped run is not counted as a pass.

PR #76 is now closed as superseded, not merged. Its implementation is represented in consolidated PR #77; all verification claims must refer to the final combined PR #77 head.

## 2026-11-09 — Consolidated refactor verification closeout

Verified against the exact PR #77 head `b37cad55f3fb6e389dead1d4ca19df2f31265674` (base `main` at `459c96cd7179810499edbec266e1f5deab3f9d4c`). PR #77 contains 30 changed files (+2,191/−1,236 lines) and remains open, unmerged, and mergeable. On this exact head, 16 GitHub Actions workflows passed: Frontend Build; Study Navigation Polish; Student Frontend Contract; Student Contract Validation; Admin Route Contract; Prepza Control API; Backend Shared Extension Contract; Backend Academic Catalog Route Contract; B2B Contract Validation; AI Generation Architecture; AI Economics Validation; E2EE Chat Validation; E2EE Security Regression; Study Hub Runtime Regression; Kokoro GPU Worker Validation; and Release Browser and Cross-System Regression. (The workflow inventory contains 16 successful runs plus one skipped run.)

Release Browser and Cross-System Regression [run 42581515451](https://github.com/apexstudying-cmd/prepza/actions/runs/42581515451) passed on this exact SHA: production image build; disposable PostgreSQL/Redis startup; Alembic migrations and controlled migration-ledger checks; app startup; mobile/tablet responsive browser checks; B2B browser-to-ledger metering regression; full disposable PostgreSQL QA; online/offline and generated-artifact browser journeys; responsive screenshot upload; and service cleanup. The separate StudyHub Library Flow [run 42581515401](https://github.com/apexstudying-cmd/prepza/actions/runs/42581515401) was skipped by workflow conditions and is not counted as a pass. The failure-log collection step was skipped because the job succeeded.

At this exact PR head, `frontend/src/App.tsx` is 10,745 lines and `app.py` is 10,139 lines. This is a structural refactor, not completion of all repository modularization: both root files remain substantial and further bounded extraction can continue later. No production deployment, live provider verification, or production-database migration is implied by these CI results.

PR #77 remains open and unmerged. These checks verify the integration branch only; `main` does not contain these changes until the PR is merged. Do not merge without the user's explicit approval.

## 2026-11-09 — Admin feature extraction and exact-head verification (PR #77)

The admin feature is now owned by four modules: `frontend/src/admin/AdminPlatform.tsx` (118 lines; navigation shell), `AdminSection.tsx` (1,921 lines; main stateful tabs), `AdminPanels.tsx` (1,251 lines; independent domain panels), and `AdminShared.tsx` (323 lines; shared types and presentation primitives). `App.tsx` imports the platform module and no longer contains the admin feature implementation. The existing section keys, route dispatch, server-side authorization boundary, API requests, CSRF headers, and state/loading/mutation workflows were retained. The Prepza control settings transformer and its workflow were updated to target the extracted AdminSection module; the Morio icon contract now counts brand marks across feature-owned admin modules.

Verified against PR #77 code head `49e2782b911e154fc649f50d4d0356944fe72d1c` (base `main` at `459c96cd7179810499edbec266e1f5deab3f9d4c`). On this exact code head, 16 workflows passed: [Frontend Build run 42593752541](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752541), [Student Frontend Contract run 42593752484](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752484), [Student Contract Validation run 42593752482](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752482), [E2EE Security Regression run 42593752427](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752427), [E2EE Chat Validation run 42593752428](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752428), [B2B Contract Validation run 42593752475](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752475), [AI Generation Architecture run 42593752464](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752464), [AI Economics Validation run 42593752461](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752461), [Admin Route Contract run 42593752415](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752415), [Prepza Control API run 42593752410](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752410), [Backend Shared Extension Contract run 42593752394](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752394), [Backend Academic Catalog Route Contract run 42593752485](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752485), [Study Navigation Polish run 42593752483](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752483), [Study Hub Runtime Regression run 42593752312](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752312), [Kokoro GPU Worker Validation run 42593752320](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752320), and [Release Browser/Cross-System Regression run 42593752604](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752604).

The full release run passed production image build, disposable PostgreSQL/Redis startup, Alembic migrations and controlled migration-ledger checks, app startup, mobile/tablet responsive browser checks, B2B browser-to-ledger metering, full disposable PostgreSQL QA, online/offline and generated-artifact browser journeys, responsive screenshot upload, and service cleanup. Failure-log collection was skipped because the run succeeded. [StudyHub Library Flow run 42593752545](https://github.com/apexstudying-cmd/prepza/actions/runs/42593752545) was skipped by workflow conditions and is not counted as a pass.

At this code head, `frontend/src/App.tsx` is 5,323 lines (down from 8,903 immediately before the admin extraction, 40.2% smaller); `app.py` remains 9,643 lines. This is improved module ownership and navigation, not completion of repository-wide decomposition. The central `AdminSection.tsx` still owns several stateful tabs and needs careful future per-tab decomposition. No production deployment, live provider verification, or production-database migration is implied by these CI results.

PR #77 remains open and unmerged at the time of this evidence. The user has authorized merging only when the exact final PR head passes the required checks; re-check the head SHA before merging. Main does not contain these changes until merge.

## 2026-11-09 — Shop browse UX remediation (PR #77; verification pending)

After the user's end-to-end feedback that Shop does not look or behave like the rest of Prepza, the first browse-focused remediation was committed on the consolidated PR #77 branch. The listing card changed from a clickable `article` to a semantic, named `button`; Shop navigation and back controls now meet a 44px minimum touch target; browse exposes active filters and a one-tap clear action; filtered-empty results are distinct from an empty marketplace; initial browse loading now has reserved-space skeleton cards; and the header follows the shared Prepza navy/gold shell pattern.

A focused `tests/test_shop_ux_contract.py` covers these source-level expectations and has been added to the Frontend Build test command. Existing browse-cache privacy and request sequencing code is retained. The KES 100/30-day seller fee, manual renewal, provider-authoritative payment verification, no-buyer-checkout rule, seller contact, moderation endpoints and existing API payloads were not intentionally changed.

**Verification state:** No GitHub Actions workflow run or commit status has been returned for the current PR head after these Shop changes. The earlier admin/refactor code head `49e2782b911e154fc649f50d4d0356944fe72d1c` had 16 passing workflows including the full release regression, but that result does not verify the later Shop changes. The new Shop UX contract, TypeScript/build, phone/tablet screenshots and buyer/seller/admin journeys remain pending on the final head. Do not close the Shop UX or release gate yet.

## 2026-11-09 — Shop responsive screenshot review and follow-up (PR #77)

Responsive screenshots from the first refreshed Shop run are available in artifact [prepza-mobile-responsive-screenshots](https://github.com/apexstudying-cmd/prepza/actions/runs/42594995289). The screenshots show the navy/gold header and filters fitting phone and tablet widths without horizontal overflow. They also exposed a one-result grid issue: `auto-fill` kept an unused column, leaving the only listing card narrow. The four 155px Shop listing/skeleton grids now use `auto-fit` to let a single result fill the available width.

The first browser run `42594995289` failed in `scripts/test_browser_mobile_responsive.py` because its text locator still expected the old Shop header tagline. The header refresh had split that copy into a shorter title line and a separate direct-contact statement, and it replaced the visible back text with explicit accessible names. The browser test was updated to assert the new copy and `Back to Home` / `Back to Shop` controls. This run did not reach the later create/payment and stale-cache checks; it is not a full Shop end-to-end pass.

The listing editor is now a semantic form with native required-field validation and one submit handler. Shop buttons keep `type="button"` by default; only the listing-save action is `type="submit"`. Source contracts now cover the form, touch targets, semantic navigation, and responsive single-result grid behavior.

**Current verification:** Full Release Browser/Cross-System Regression run [42595814104](https://github.com/apexstudying-cmd/prepza/actions/runs/42595814104) was started against code head `91ae94195bd21be3142a9216a44bebcea78bc18e`; it was still in progress at this documentation update. Frontend Build and the other PR workflows were queued/in progress on that same code head. These results must be refreshed after the final documentation commits; do not mark Shop UX verified until the final code head has passing Frontend Build and release regression with screenshots.

### Frontend Build result for Shop UX code head

Frontend Build [run 42595814116](https://github.com/apexstudying-cmd/prepza/actions/runs/42595814116) passed on code head `91ae94195bd21be3142a9216a44bebcea78bc18e`: 112 frontend/source-contract tests passed, 5 offline Library regression tests passed, the functional-wiring and ORM/schema drift audits passed, TypeScript completed, service-worker JavaScript validation passed, and the production frontend build passed. This includes the new Shop UX contracts for semantic cards/navigation, filters/empty states, touch targets, responsive single-result grids, and native listing-form validation.

The full Release Browser/Cross-System Regression [run 42595814104](https://github.com/apexstudying-cmd/prepza/actions/runs/42595814104) was still in progress after disposable services and Alembic/migration-ledger checks passed; browser and full database QA stages had not all completed at this note. The successful Frontend Build does not substitute for those runtime checks.

### Responsive browser result — code head `91ae94195bd21be3142a9216a44bebcea78bc18e`

In Release Browser run `42595814104`, the mobile/tablet responsive browser step completed successfully after the Shop header locator updates. This confirms the test reached the refreshed Shop route and completed the existing phone-small, phone-standard and tablet-portrait responsive journey without the earlier stale-copy timeout. The run then advanced to B2B browser-to-ledger metering; full PostgreSQL QA and online/offline generated-artifact journeys were still pending. Final release status remains open until the entire run completes.

### Full disposable PostgreSQL QA result — code head `91ae94195bd21be3142a9216a44bebcea78bc18e`

The full disposable PostgreSQL QA suite in Release Browser run `42595814104` completed successfully after the phone/tablet browser and B2B browser-to-ledger steps passed. The final online/offline and generated-artifact browser journeys were still in progress at this update, followed by screenshot upload and service cleanup. Do not call the overall release regression passed until those remaining steps complete.

## 2026-11-09 — Full refactor/Shop browser regression milestone

Release Browser and Cross-System Regression [run 42595814104](https://github.com/apexstudying-cmd/prepza/actions/runs/42595814104) passed on code head `91ae94195bd21be3142a9216a44bebcea78bc18e`. It completed the production app image build, disposable PostgreSQL/Redis startup, Alembic migrations, controlled migration-ledger checks, app startup, phone-small/phone-standard/tablet-portrait browser checks, B2B browser-to-ledger metering, full disposable PostgreSQL QA, online/offline and generated-artifact browser journeys, responsive screenshot upload, and cleanup. Frontend Build [run 42595814116](https://github.com/apexstudying-cmd/prepza/actions/runs/42595814116) passed 112 source/transform tests, 5 offline Library tests, audits, TypeScript and production build. The other 15 PR workflows on this exact code head passed; StudyHub Library Flow was skipped and is not counted as a pass.

A further screenshot review then found that the fixed global bottom navigation could obscure lower Shop content on the shortest phone viewport. Shop now reserves safe-area-aware bottom scroll space, and the responsive browser test scrolls the seller's `Save & publish` action into view and checks that it clears the fixed nav. This is a new code change after `91ae941`; the follow-up Frontend Build and Release Browser runs on code head `d1a5fd8adb49aff443f7578d861b5cf7c7014d65` are queued. The successful `91ae941` run does not verify that later bottom-nav fix.

### Bottom-navigation clearance Frontend Build — code head `d1a5fd8adb49aff443f7578d861b5cf7c7014d65`

Frontend Build [run 42596828203](https://github.com/apexstudying-cmd/prepza/actions/runs/42596828203) passed on the follow-up Shop code: 114 frontend/source-contract tests, 5 offline Library tests, functional-wiring and ORM/schema audits, TypeScript, service-worker validation and production build. The new contract verifies safe-area-aware bottom padding; the Shop form submit action is now checked by the responsive browser journey for clearance above the fixed global navigation. Release Browser run [42596828231](https://github.com/apexstudying-cmd/prepza/actions/runs/42596828231) is queued on the same code head and must complete before the bottom-navigation fix is called browser-verified.

### Bottom-nav browser assertion harness correction

Release Browser run `42596828231` reached the updated responsive Shop flow and captured the listing form after scrolling. Its screenshots show the `Save & publish` and Cancel actions fully above the fixed global nav on phone-small. The job then failed in the new assertion because Playwright's `bounding_box()` returns `x/y/width/height`, not `top/bottom`; this was a test-harness KeyError on all three viewports, not an overlap assertion failure. The browser check now compares `y + height` with the nav's `y`. Follow-up run on code head `76fcff95c025536ab5e7f6270184d411d92271bd` is pending; do not count the bottom-nav check as passed until that run completes.

### Playwright bounds correction Frontend Build

Frontend Build [run 42597710544](https://github.com/apexstudying-cmd/prepza/actions/runs/42597710544) passed on code head `76fcff95c025536ab5e7f6270184d411d92271bd`: 114 frontend/source-contract tests, 5 offline Library tests, audits, TypeScript, service-worker validation and production build. This validates the code and corrected test syntax; the responsive browser check is still pending in Release Browser run `42597710733`.

### Bottom-nav clearance responsive pass — code head `76fcff95c025536ab5e7f6270184d411d92271bd`

Release Browser run [42597710733](https://github.com/apexstudying-cmd/prepza/actions/runs/42597710733) passed the phone-small, phone-standard and tablet-portrait responsive browser step. The corrected Playwright assertion completed on all three viewports and confirmed the listing editor's `Save & publish` action can be scrolled fully above the fixed global navigation. Production image build, disposable PostgreSQL/Redis startup, Alembic migration and controlled migration-ledger checks also passed. B2B metering, full disposable PostgreSQL QA and online/offline generated-artifact journeys remained in progress at this update.

## 2026-11-09 — AdminSection controller/view split

The admin render layer is now decomposed: `AdminSection.tsx` is 172 lines; `useAdminSectionController.ts` is 934 lines and owns the original state/effects/API/CSRF/mutation logic; `AdminSectionCoreViews.tsx` is 783 lines; and `AdminSectionPlatformViews.tsx` is 368 lines. The view components receive typed `Pick<AdminSectionController, ...>` props and do not import the API client. The controller hook remains unconditional, preserving the previous state/effect lifetime when switching admin tabs.

Focused source-contract tests passed in Frontend Build run `42599305452` (118 source/transform tests and 5 offline Library tests passed). TypeScript then reported two `AdminPayment` type references missing from the new core view module. I added the missing type-only import in commit `82b792a`. Prepza Control API [run 42599433232](https://github.com/apexstudying-cmd/prepza/actions/runs/42599433232) and Backend Shared Extension Contract [run 42599433202](https://github.com/apexstudying-cmd/prepza/actions/runs/42599433202) passed on the controller/view split. **The exact current head still needs a fresh TypeScript/Frontend Build pass**; do not count the admin view split as fully CI-verified yet.

### Bottom-navigation Shop regression complete — code head `76fcff95c025536ab5e7f6270184d411d92271bd`

Release Browser and Cross-System Regression [run 42597710733](https://github.com/apexstudying-cmd/prepza/actions/runs/42597710733) passed all steps on this code head: production image build; disposable PostgreSQL/Redis; Alembic and controlled migration-ledger checks; app startup; phone-small/phone-standard/tablet-portrait responsive journeys including the Shop form action vs fixed bottom-nav assertion; B2B browser-to-ledger regression; full disposable PostgreSQL QA; online/offline and generated-artifact browser journeys; responsive screenshot upload; cleanup. Frontend Build [run 42597710544](https://github.com/apexstudying-cmd/prepza/actions/runs/42597710544) passed 114 frontend/source-contract tests, 5 offline Library tests, audits, TypeScript and production build. The 15 other workflows on that code head passed; StudyHub Library Flow was skipped by workflow conditions and is not counted as a pass.

This verifies the responsive Shop browse/create-form slice and bottom-nav clearance, not every buyer/seller/admin screen. The deeper Shop flow audit (detail, Saved/My Listings, in-app seller contact, report and moderation) remains a follow-up. The later AdminSection view split is after this tested code head and still needs a fresh Frontend Build/TypeScript pass.


## 2026-11-09 — AdminSection controller/view split exact-head verification

The AdminSection split is verified on code head `82b792a64aeec6af70e38e508c44afca33666c1e`. Frontend Build [run 42599433294](https://github.com/apexstudying-cmd/prepza/actions/runs/42599433294) passed, including source contracts, TypeScript and the production build. Release Browser and Cross-System Regression [run 42599433357](https://github.com/apexstudying-cmd/prepza/actions/runs/42599433357) passed its complete job: production image build; disposable PostgreSQL/Redis; Alembic and controlled migration-ledger checks; app startup; phone-small, phone-standard and tablet-portrait browser checks; B2B browser-to-ledger metering; full disposable PostgreSQL QA; online/offline generated-artifact journeys; screenshot upload; and cleanup. The complete workflow inventory has 16 successful workflows and one skipped StudyHub Library Flow workflow, which is not counted as a pass.

The current PR #77 head is `7d6fa6545c8c4bb666a7690e62752eee8ca209e1`. Commits after the tested application-code head contain documentation updates, a comment-only workflow clarification, and no runtime application-code changes. PR #77 remains open and unmerged. This does not verify the remaining end-to-end Shop detail, Saved/My Listings, seller-contact, report and moderation journeys, nor live external providers or production release gates.


## 2026-11-11 — Admin domain-panel extraction — code head `99796c39e81f2ed79949e9b492b31a5541de5d8b`

Frontend Build [run 43001624586](https://github.com/apexstudying-cmd/prepza/actions/runs/43001624586) passed. The source-transform/boundary step passed 120 tests, including the new Admin domain-panel boundary contract and updated legacy Admin ownership contract. The offline Library regression passed 5 tests. Functional-wiring and ORM/schema audits passed, TypeScript passed, service-worker JavaScript validation passed, and the production Vite build completed successfully. The first attempt on the prior code head failed because an older contract expected component implementations to live directly in `AdminPanels.tsx`; the test was updated to validate the compatibility barrel and the new owning modules. The corrected exact-head Frontend Build is green.

At the time of this note, Release Browser and Cross-System Regression [run 43001624499](https://github.com/apexstudying-cmd/prepza/actions/runs/43001624499) had not completed. Do not count this refactor as full release-regression verified until that run and the other relevant PR workflows complete. PR #77 remains open and unmerged.


## 2026-11-11 — Exact-head Release Browser/Cross-System Regression passed

Release Browser and Cross-System Regression [run 43001889849](https://github.com/apexstudying-cmd/prepza/actions/runs/43001889849) passed on exact PR #77 head `949530b97fea9df8557eddbd408f2c667130c511`. The job built the production image; started disposable PostgreSQL/Redis; passed Alembic and controlled migration-ledger checks; passed phone-small (360x800), phone-standard (390x844), and tablet-portrait (768x1024) browser checks; passed B2B browser-to-ledger metering; passed the full disposable PostgreSQL QA suite; passed online/offline Study Hub and generated-artifact journeys; uploaded 12 responsive screenshots (artifact [prepza-mobile-responsive-screenshots](https://github.com/apexstudying-cmd/prepza/actions/runs/43001889849/artifacts/13845874778)); and cleaned up disposable services/volumes. Frontend Build [run 43001890115](https://github.com/apexstudying-cmd/prepza/actions/runs/43001890115) also passed on the same exact head. Of 17 workflows on the head, 16 succeeded and StudyHub Library Flow was skipped by workflow conditions; the skipped workflow is not counted as a pass. This verifies the PR branch, not production deployment or live provider behavior.

The screenshot artifact was downloaded and inspected. It confirms the Shop browse and listing-editor layouts at phone/tablet sizes, including fixed-bottom-navigation clearance. It does not prove Shop visual consistency or all buyer/seller/admin journeys: detail, Saved/My Listings, seller contact, reporting and moderation still need a dedicated browser walkthrough. Shop remains in progress; live Paystack and R2 provider behavior remains unverified. PR #77 remains open and unmerged.


## 2026-11-11 — Podcast Player extraction and Shop role journeys — exact PR #77 head

Exact code head: `76a435d91db27ca09292e20d16c31ec2b34c9884` (PR #77; base `459c96cd7179810499edbec266e1f5deab3f9d4c`). PR #77 remains open and unmerged.

- Podcast Player now lives in `frontend/src/screens/podcast/PodcastPlayerScreen.tsx` (349 lines) with explicit props for the existing app-owned API, offline cache, navigation and activity callbacks. `frontend/src/App.tsx` is 5,034 lines and `app.py` is 9,643 lines at this head. This is a behavior-preserving extraction; it does not finish backend modularization.
- Offline fix: when the browser is offline, the player checks the account-scoped cached audio Blob before consulting a service-worker-cached `ready` descriptor. The descriptor's `audio_url` can still point at the network and is not itself a playable offline asset.
- Release logs confirm podcast activity-credit continuation while hidden, no credit while paused, 12 canonical generated-material GETs cached with server-side private ownership, zero generation POSTs during offline replay, actual cached podcast descriptor + Blob playback offline, and successful reopen after reload.
- Shop visual pass aligns the header/tab hierarchy and listing card typography/image proportions with Prepza's Home language while preserving 44px targets, existing navigation/API and the KES 100 per 30-day seller fee.
- New real-browser Shop journey verifies buyer browse/detail/save/Saved/report/in-app contact/WhatsApp visibility; seller My listings/pause/mark-sold/paid-form disclosure; and admin approve/reject/report resolution/payment-review notes and allow-retry. The moderation approval fixture uses a synthetic uploaded-photo key; no live R2 upload or Paystack transaction is implied.

Frontend Build [run 43023202179](https://github.com/apexstudying-cmd/prepza/actions/runs/43023202179) passed on this exact head. Release Browser and Cross-System Regression [run 43023202418](https://github.com/apexstudying-cmd/prepza/actions/runs/43023202418) passed the production image build, disposable PostgreSQL/Redis, Alembic and controlled ledger, phone/tablet browser checks, Shop role journeys, B2B browser-to-ledger, 99 disposable PostgreSQL QA tests, online/offline Study Hub and generated-artifact journeys, screenshot upload and service cleanup. Sixteen workflows succeeded; StudyHub Library Flow was skipped by workflow conditions and is not counted as a pass. Responsive/Shop screenshots: [artifact 13855748767](https://github.com/apexstudying-cmd/prepza/actions/runs/43023202418/artifacts/13855748767).

Shop remains IN_PROGRESS because live Paystack sandbox and real R2 object/header checks remain unverified. The overall release remains BLOCKED. PR #77 remains unmerged; no deployment, live payment or production-database migration was performed.


## 2026-11-12 — PR #77 merged; exact-head architecture and Shop verification

The consolidated architecture/Shop integration [PR #77](https://github.com/apexstudying-cmd/prepza/pull/77) was squash-merged to main as [48a11afa5ca9b582d656cd83030f5dfefc87e22f](https://github.com/apexstudying-cmd/prepza/commit/48a11afa5ca9b582d656cd83030f5dfefc87e22f). The exact PR code head tested before merge was 3fcc2b3fbd9605c14c22a6b587475a779d559150, based on main 459c96cd7179810499edbec266e1f5deab3f9d4c. This records pre-merge exact-head CI; no separate post-merge CI result is claimed.

### Frontend Build

[Frontend Build run 43024634109](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634109) passed on exact code head:
- 124 frontend/source-transform/module-boundary tests passed.
- 5 offline Library regression tests passed.
- Functional-wiring and ORM/schema drift audits passed.
- TypeScript typecheck passed.
- Service-worker JavaScript validation passed.
- Production Vite build passed.

### Release Browser and Cross-System Regression

[Release Browser run 43024634046](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634046) passed on the same exact code head:
- Production application image built; disposable PostgreSQL and Redis started.
- Alembic migrations and the controlled SQL migration ledger were applied to disposable PostgreSQL; app startup passed.
- Phone-small (360x800), phone-standard (390x844), and tablet-portrait (768x1024) browser checks passed.
- Dedicated Shop buyer, seller and admin browser journeys passed.
- B2B browser-to-ledger metering regression passed.
- Full disposable PostgreSQL QA passed: **99 passed, 0 failed** (3,536 warnings).
- Online/offline Study Hub lifecycle and generated-artifact replay passed, including cached podcast audio Blob playback/reload and zero generation POSTs during offline replay.
- Responsive screenshots uploaded; disposable services/volumes cleaned up.

The workflow inventory for the exact code head contained 16 successful workflows: Frontend Build, Release Browser/Cross-System Regression, Study Navigation Polish, Student Frontend Contract, Student Contract Validation, Admin Route Contract, Prepza Control API, Backend Shared Extension Contract, Backend Academic Catalog Route Contract, B2B Contract Validation, AI Generation Architecture, AI Economics Validation, E2EE Chat Validation, E2EE Security Regression, Study Hub Runtime Regression, and Kokoro GPU Worker Validation. StudyHub Library Flow was conditionally skipped and is not counted as a pass.

### Shop browser journeys and visual review

The release log confirms:
- **Buyer:** browse and open listing detail, save the listing, verify it in Saved, report with details, and contact the seller.
- **Seller:** open My Listings, inspect an owned listing, pause it, mark it sold, and reach the paid listing form with the KES 100/30-day disclosure.
- **Admin:** approve and reject listings, resolve a buyer report, and document payment review before allowing retry.

The Shop admin approval fixture uses a synthetic uploaded-photo object-key reference to exercise the moderation rule; it does not prove a real R2 upload. Paystack is mocked in the disposable PostgreSQL tests. Neither the browser fixture nor the mocked provider tests count as real Paystack/R2 provider verification.

The [16-image screenshot artifact 13856133486](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634046/artifacts/13856133486) was downloaded and inspected. It includes Home and Shop at phone/tablet sizes, the listing editor, stale-cache states, buyer Saved/reported detail, seller listing detail and admin moderation. The pass confirms responsive composition, the Prepza navy/gold header and underline-tab hierarchy, familiar white-card surfaces, listing-card image proportions and fixed bottom navigation. It is not a student usability study or final visual sign-off.

### Current architecture snapshot and limits

On merged main 48a11afa5ca9b582d656cd83030f5dfefc87e22f:
- frontend/src/App.tsx: **5,034 lines**.
- app.py: **9,643 lines**.
- Admin: AdminSection.tsx 172 lines; useAdminSectionController.ts 934; AdminSectionCoreViews.tsx 783; AdminSectionPlatformViews.tsx 368; AdminGrowthPanels.tsx 531; AdminDomainPanels.tsx 728; AdminPanels.tsx remains a compatibility barrel.
- PodcastPlayerScreen.tsx: 349 lines, with offline cached-Blob replay retained.

The frontend architecture refactor is materially advanced but not complete. ChatDetail/Chats, DocumentStudy/Reader, generation flows, Home/Explore and app-shell orchestration remain high-coupling areas. Backend route/service/model decomposition remains open.

The overall release remains **BLOCKED**. The populated-database migration/backup-restore rehearsal must be repeated through Alembic head 20261030_shared_study_streak; Paystack sandbox and R2 object/header checks need safe staging credentials; document page-text migration/backfill and representative citation review remain open; Sentry delivery and request-ID propagation need verification; B2B viewability retains its client-observed 1.5-second limitation. No production deployment, live payment, purchase, new paid service, or billable GPU work was performed.

## 2026-11-12 — current-main post-merge verification and populated-database migration

The latest verified runtime code head is `0f393bd011d6047915cbb12a15acac87f21102c0`; current main is documentation-only commit `09bd1d82910d83797da2303a9f42afbd1739fbfe`. The repository had no open PRs at verification time.

- **Frontend Build:** [run 43171345722](https://github.com/apexstudying-cmd/prepza/actions/runs/43171345722) passed 124 source/transform tests, 5 offline Library tests, functional-wiring and ORM/schema audits, TypeScript, service-worker validation and production Vite build.
- **Release Browser/Cross-System Regression:** [run 43171345717](https://github.com/apexstudying-cmd/prepza/actions/runs/43171345717) passed on the exact current main SHA. The job built the production image, started disposable PostgreSQL/Redis, applied Alembic and controlled SQL-ledger migrations, started the app, passed phone-small (360x800), phone-standard (390x844) and tablet-portrait (768x1024), passed Shop buyer/seller/admin browser journeys and B2B browser-to-ledger checks, passed 99 disposable PostgreSQL QA tests (3536 warnings), passed online/offline Study Hub and generated-artifact journeys, uploaded screenshots (artifact [13922288483](https://github.com/apexstudying-cmd/prepza/actions/runs/43171345717/artifacts/13922288483)), and cleaned up disposable services.
- **Release QA Trace:** [run 43171345768](https://github.com/apexstudying-cmd/prepza/actions/runs/43171345768) passed all 11 feature traces with 0 failures and 0 warnings on the exact current main SHA. The previous trace attempt on 732760 failed because three manifest entries still looked for extracted study models in `app.py`; commit 0f393 updates `qa/release_manifest.json` to point at `study_models.py` and `document_models.py`, and the rerun is green.
- **Current push workflow inventory:** 13 observed push-triggered workflows on runtime head 0f393 completed successfully; after the documentation-only 09bd1d commit, all 12 push-triggered workflows completed successfully again. Conditional or PR-only workflows are not counted as passes.

### Populated-database migration and backup/restore

PostgreSQL Backup Restore Rehearsal [run 43171200015](https://github.com/apexstudying-cmd/prepza/actions/runs/43171200015) passed both jobs on code commit `73276018786bdaf007396c514fa0f358145138a7`:

1. **Existing database upgrade/data preservation:** created a representative prior-revision database at `20261005_chat_attach_source_doc`; seeded an existing document-content row and generated material before upgrade; upgraded to `20261030_shared_study_streak`; verified the document/material rows survived, `document_content.material_id` is nullable with its foreign key, Shop listing/saved/report tables and posting-payment review columns exist, and shared-streak tables exist.
2. **PostgreSQL custom dump/restore:** created a PostgreSQL 17 custom-format backup, restored it into a new disposable database, matched Alembic revision `20261030_shared_study_streak` and all 116 public tables, preserved the sentinel row, and connected the application to the restored database for a SQLAlchemy sentinel read. The disposable restore database and CI containers were cleaned up.

The migration/restore run is on 732760 and the full release-browser run is on 0f393. The only intervening commit updates the QA trace manifest to follow extracted model files, not application runtime behavior. Nevertheless, the strict final `clean_full_regression` gate remains **NOT_TESTED** until migration, backup/restore and the full release suite are rerun together on one exact SHA.

The Shop buyer/seller/admin journeys and responsive checks are now green on current main. The 16-image visual review artifact [13856133486](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634046/artifacts/13856133486) remains the reviewed design reference. It confirms the compact underline tabs, navy/gold shell, white-card surfaces, 124px listing-image treatment and clearer price/title/meta hierarchy; it is not a student usability study. Real Paystack sandbox checkout/webhooks and real R2 object/header operations remain NOT_TESTED. The overall release remains BLOCKED; no production database, live payment, deployment, paid service or billable GPU operation was touched.

## 2026-11-13 — consolidated architecture candidate #79

- **Candidate:** `0c29859b3eb3b7acf3593e97eb9d08c57ac96acc`, PR [#79](https://github.com/apexstudying-cmd/prepza/pull/79), draft.
- **Frontend Build:** [43389767091](https://github.com/apexstudying-cmd/prepza/actions/runs/43389767091) PASS — 170 source/transform tests, 5 offline Library tests, functional/schema audits, TypeScript, service-worker checks and production Vite build.
- **Backend Shared Extension Contract:** [43389767160](https://github.com/apexstudying-cmd/prepza/actions/runs/43389767160) PASS — 45 tests and module compilation.
- **Other focused PR checks:** Admin Route [43389767044], Academic Catalog [43389767054], E2EE Chat [43389767040], E2EE Security [43389767197], Study Navigation [43389767037], Study Hub Runtime [43389767124], Student Frontend [43389767152], Student Contract [43389767043], B2B [43389767048], AI Economics [43389767174], AI Generation [43389767246], Prepza Control API [43389767310] and Kokoro Worker [43389767162] all PASS on the same candidate SHA. StudyHub Library Flow [43389767147] was SKIPPED by its path condition.
- **Release Browser/Cross-System Regression:** [43389767185](https://github.com/apexstudying-cmd/prepza/actions/runs/43389767185) PASS on exact SHA. Production image, disposable PostgreSQL/Redis, Alembic/SQL ledger, phone-small (360x800), phone-standard (390x844), tablet-portrait (768x1024), Shop buyer/seller/admin, B2B browser-to-ledger, 99 PostgreSQL QA tests, offline Study Hub lifecycle, multi-document generated-material replay, podcast descriptor/audio Blob replay and cleanup all passed. The 99-test suite emitted 3,536 warnings; warnings were not treated as failures.
- **Screenshots:** [artifact 14020905208](https://github.com/apexstudying-cmd/prepza/actions/runs/43389767185/artifacts/14020905208), 16 images. Key Shop browse, tablet browse, listing form, stale-cache, buyer, seller and admin screens were reviewed. The existing global Admin Platform floating control overlaps the bottom navigation on the admin screenshot.
- **Current main:** `64930add02dad22074500c3e6aa48ced19524e81` (documentation-only update); underlying code head `72f08742832dbc8a4b09469fadb72eea06ddf6da` had 11 observed push-triggered workflows all PASS.
- **Not same-SHA:** populated-database upgrade and PostgreSQL 17 backup/restore passed separately in [43171200015](https://github.com/apexstudying-cmd/prepza/actions/runs/43171200015) on `73276018786bdaf007396c514fa0f358145138a7`. The backup workflow does not currently trigger on application Python changes. `clean_full_regression` remains NOT_TESTED until that rehearsal runs on the same SHA.
- **Release disposition:** BLOCKED. Real Paystack/SES/OpenAI/R2/audio-GPU provider checks, page-text migration/backfill and citation review, external notification/request-ID delivery, B2B viewability, Home/PWA and same-SHA backup/restore remain open.

## 2026-11-14 — exact consolidated candidate verification

Candidate [PR #79](https://github.com/apexstudying-cmd/prepza/pull/79), exact head `edcfad751e4f3774e297219ecbb4c22cc31ef854`.

- **Frontend Build:** [43566535402](https://github.com/apexstudying-cmd/prepza/actions/runs/43566535402) PASS — 170 source/transform contracts, 5 offline Library tests, functional wiring audit, ORM/schema audit, TypeScript, service-worker validation and production Vite build.
- **Release Browser/Cross-System Regression:** [43566535290](https://github.com/apexstudying-cmd/prepza/actions/runs/43566535290) PASS on the same exact SHA — production image, disposable PostgreSQL/Redis, Alembic/controlled SQL ledger, 360x800/390x844/768x1024 responsive checks, Shop buyer/seller/admin, B2B browser-to-ledger, 99 disposable PostgreSQL tests (3,536 warnings), Study Hub online/offline lifecycle, multi-document generated-material replay, cached podcast descriptor/audio Blob, screenshot upload and disposable-service cleanup.
- **Shop role output:** seller E2EE public-key registration PASS; ChatDetail conversation load PASS; buyer browse/detail/save/report/contact and encrypted in-app message PASS; seller My Listings/pause/sold/paid listing form PASS; admin approve/reject/report resolution/payment review PASS. The Admin Platform floating-control clearance assertion passed after the shell offset change.
- **B2B browser-to-ledger:** PASS — offscreen and offline impressions generated no event/debit; fresh continuous visibility qualified; lost-response retry reused the same UUID; rapid-click and duplicate-click replay did not double-bill; raw clicks and unique/billable clicks reconciled in reports.
- **PostgreSQL Backup Restore Rehearsal:** [43566535421](https://github.com/apexstudying-cmd/prepza/actions/runs/43566535421) PASS on the same exact SHA — existing database upgraded from `20261005_chat_attach_source_doc` to `20261030_shared_study_streak` with seeded document/material preserved; Shop/streak schema verified; PostgreSQL 17 custom dump restored to a separate database with matching Alembic state/table count/sentinel; application health and database-backed universities smoke requests passed.
- **Other triggered workflows:** all 17 triggered workflows PASS on `edcfad751e4f3774e297219ecbb4c22cc31ef854`; StudyHub Library Flow [43566535404](https://github.com/apexstudying-cmd/prepza/actions/runs/43566535404) was SKIPPED by path conditions.
- **Screenshots:** [artifact 14102507070](https://github.com/apexstudying-cmd/prepza/actions/runs/43566535290/artifacts/14102507070), 17 images. Reviewed Home and Shop phone views, Shop tablet browse, buyer chat message, seller listing and admin moderation. The Admin Platform control now clears the five-item navigation.
- **Disposition:** `database_alembic`, `existing_database_migration`, `storage_backup_restore` and one-SHA `clean_full_regression` are PASS for this candidate. Shop remains IN_PROGRESS because real Paystack sandbox and R2 evidence is absent. Overall release remains BLOCKED by provider/staging, retrieval/citation, external monitoring, B2B viewability, Home/PWA and deployment gates. No production data or live provider was touched.


## 2026-11-14 — Upload/Choice/Processing extraction and exact-head release verification

- **Candidate:** PR [#79](https://github.com/apexstudying-cmd/prepza/pull/79), exact code head c494d147393035ac40bc8875f62d1ff6339c477a, still draft and unmerged.
- **Code boundary:** active UploadScreen, UploadShareChoiceScreen and ProcessingScreen moved to frontend/src/screens/upload/UploadFlowScreens.tsx. The app keeps route and active-document state and injects its existing TopBar. Shared getFileExtension/sha256Hex moved to frontend/src/lib/fileUtils.ts; file allow-list, 50 MiB document limit, 20 MiB chat attachment limit and image types moved to frontend/src/screens/upload/uploadConfig.ts. ChatDetail and ChatOptions still receive the same helper/limits.
- **Behavior-preservation contract:** file type/size checks, SHA-256, /me CSRF token, POST /documents, signed PUT, one 409-only confirmation retry after 1.5 seconds, duplicate-registration branch, local-first offline File persistence, private-by-default sharing choice, processing polling every 2.5 seconds, terminal states, timer cleanup, route IDs and AppShell no-nav policy are preserved. The moved screen bodies were not redesigned and no API behavior changed.
- **Frontend Build:** [43570716681](https://github.com/apexstudying-cmd/prepza/actions/runs/43570716681) PASS — 179 source/transform tests, 5 offline Library tests, functional wiring audit, ORM/schema audit, TypeScript, service-worker validation and production Vite build.
- **Release Browser/Cross-System Regression:** [43570716679](https://github.com/apexstudying-cmd/prepza/actions/runs/43570716679) PASS on the same SHA — production image, disposable PostgreSQL/Redis, Alembic/SQL ledger, phone-small (360x800), phone-standard (390x844), tablet-portrait (768x1024), Shop buyer/seller/admin, B2B browser-to-ledger, 99 PostgreSQL QA tests (3,536 warnings), online/offline Study Hub, generated-artifact replay and screenshot upload. Offline artifact replay explicitly made no generation POST requests.
- **PostgreSQL Backup Restore Rehearsal:** [43570716644](https://github.com/apexstudying-cmd/prepza/actions/runs/43570716644) PASS on the same SHA — existing-database migration/data preservation and PostgreSQL 17 custom-format backup/restore both passed; restored-data application smoke tests passed.
- **Other triggered workflows:** all 17 triggered workflows PASS on c494d147393035ac40bc8875f62d1ff6339c477a; StudyHub Library Flow [43570716663](https://github.com/apexstudying-cmd/prepza/actions/runs/43570716663) was SKIPPED by path condition.
- **Screenshot artifact:** [14103724866](https://github.com/apexstudying-cmd/prepza/actions/runs/43570716679/artifacts/14103724866), 17 responsive images captured. Shop source is unchanged from the previous reviewed Shop visual artifact [14102507070](https://github.com/apexstudying-cmd/prepza/actions/runs/43566535290/artifacts/14102507070).
- **Initial contract mismatch:** Frontend Build [43570635198](https://github.com/apexstudying-cmd/prepza/actions/runs/43570635198) failed on intermediate head ac06cbd29ba04a27ced5932a842ef1cf620f07cd because the Morio identity test still counted the Processing screen's /icon-192.png from App.tsx. The test was retargeted to UploadFlowScreens and retained its original minimum-count assertion; final Frontend Build passed without weakening tests.
- **Disposition:** database_alembic, existing_database_migration, storage_backup_restore, mobile_responsive_visual, cross_system_journeys, ci_release_workflows and one-SHA clean_full_regression are PASS on this candidate. Shop remains IN_PROGRESS pending real Paystack sandbox and R2 evidence. Overall release remains BLOCKED by provider/staging, retrieval/citation, external monitoring, B2B viewability, remaining architecture and deployment gates. No production data, live payment, deployment, paid service or billable GPU operation was touched.


## 2026-11-14 — PublishLibrary module extraction (PR #79)

The active PublishLibrary screen was moved from App.tsx to frontend/src/screens/library/PublishLibraryScreen.tsx. App.tsx retains the existing route and active-document state and injects EmptyState. The original screen body, publish API request, ready-document eligibility, rights confirmation, CSRF header, payload fields and navigation destinations were preserved.

The module-aware transform in tools/apply_library_publish_context_ux.py now applies to the extracted screen and is idempotent. A new temporary-tree test executes the transform twice and checks the second run is a no-op. The upload/publish verifier follows the extracted UploadFlowScreens and PublishLibraryScreen modules and checks the shared navigation type.

- **Candidate:** PR #79 head 8a78cd0e6ae87e8a08c3739b5aca50f9dbe493fd (draft; not merged).
- **Frontend Build:** [43583027683](https://github.com/apexstudying-cmd/prepza/actions/runs/43583027683) PASS. The source/module/transform suite passed 180 tests; the offline Library regression passed 5 tests; upload/publish module ownership verification, functional-wiring audit, ORM/schema drift audit, TypeScript, service-worker validation and production Vite build all passed. The build log confirms the Library publish academic-context transform executed against the module.
- **Full Release Browser:** [43583027599](https://github.com/apexstudying-cmd/prepza/actions/runs/43583027599) PASS on application-code head 8a78cd0e6ae87e8a08c3739b5aca50f9dbe493fd: production image, disposable PostgreSQL/Redis and migrations, responsive phone/tablet, Shop buyer/seller/admin journeys, B2B browser-to-ledger, 99 disposable PostgreSQL tests, online/offline Study Hub and generated-artifact/podcast Blob replay, screenshots and cleanup. This is broad cross-system evidence, not a dedicated PublishLibrary usability study or live provider verification. PostgreSQL Backup Restore Rehearsal [43583027733](https://github.com/apexstudying-cmd/prepza/actions/runs/43583027733) also PASS on the same exact application-code head: existing-database upgrade/data preservation and PostgreSQL custom-format dump/restore both succeeded. All 17 triggered workflows passed; StudyHub Library Flow [43583027630](https://github.com/apexstudying-cmd/prepza/actions/runs/43583027630) was skipped by path condition.
- **Source sizes:** App.tsx 2,552 lines; PublishLibraryScreen.tsx 241 lines; app.py 8,791 lines.
- **Intermediate test corrections:** initial runs exposed stale assertions that expected the moved component/helper imports in App.tsx and an upload verifier that expected the Screen union to remain inline. Tests now assert module ownership and the shared navigation type; no implementation behavior assertion was removed.

No production database, deployment, live payment, new paid service or billable GPU operation was performed. Overall release remains BLOCKED by provider, retrieval/citation, monitoring, B2B viewability, Home/PWA and deployment gates.


## 2026-11-14 — Subscription/Payment characterization suite

The initial characterization suite for the existing inline SubscriptionScreen, PaymentScreen, PaymentSuccessScreen, PaymentFailureScreen and PaymentHistoryScreen passed before extraction. Frontend Build [43583651298](https://github.com/apexstudying-cmd/prepza/actions/runs/43583651298) on test/workflow head 7f9b2072472710c2d794b090e88a3647609e4809 passed 185 source/module/transform tests and five offline Library tests, then TypeScript, production Vite build, service-worker and architecture audits. This protects lifted selectedPlan state, plan/status/usage API reads, CSRF checkout request/payload, Paystack redirect_url navigation, duplicate-submit guard, payment-history statuses, pending/failure distinction and success timer cleanup. No billing implementation moved and no payment request was made.


## 15 November 2026 — latest verified candidate before ambassador route extraction

Exact code head: `b24d583f054f056161c714a15d558406672acb4d` on PR #79.

- **Frontend Build:** [43686512095](https://github.com/apexstudying-cmd/prepza/actions/runs/43686512095) PASS — source/transform contracts, offline Library regression, functional-wiring audit, ORM/schema audit, TypeScript, service-worker validation and production Vite build.
- **Release Browser and Cross-System Regression:** [43686511971](https://github.com/apexstudying-cmd/prepza/actions/runs/43686511971) PASS — the responsive/cross-system release job completed successfully on this code head.
- **PostgreSQL Backup Restore Rehearsal:** [43686511937](https://github.com/apexstudying-cmd/prepza/actions/runs/43686511937) PASS — both the existing-database upgrade/data-preservation job and the PostgreSQL custom dump/restore job succeeded.
- **Workflow inventory:** 17 triggered workflows succeeded. StudyHub Library Flow [43686511919](https://github.com/apexstudying-cmd/prepza/actions/runs/43686511919) was SKIPPED by its path condition and is not counted as a pass.
- **Source snapshot:** App.tsx 2,130 lines; app.py 6,328; PublishLibraryScreen 241; SubscriptionScreens 415; AdminSection 172; useAdminSectionController 934.
- **Disposition:** this is a verified code candidate, not a launch approval. Shop automated role journeys and responsive checks are covered by Release Browser, but real Paystack/R2 evidence remains NOT_TESTED. B2B browser metering passes its current contract, but server-side proof of the client dwell condition remains unresolved.

## 15 November 2026 — ambassador route extraction (verification pending)

The student ambassador endpoints are being moved into `ambassador_routes.py` through the existing route registry. The existing settings/tier/referral-code helpers remain in `app.py` for shared referral lifecycle hooks. Route registration order, endpoint names, methods, CSRF and rate-limit decorators are preserved. The existing real-DB payout-bundle regression remains in `tests/test_local_qa_real_world.py`; new route-registry contracts cover all seven endpoint mappings and guard placement. **NOT_TESTED** until the workflows triggered by the new code head complete.


## Pull-request verification — 2026-11-16 (Create menu screen extraction, PR #79)

Code commit `38e656e6670bbafcc5f22233210c8f3183e22269` extracts the active `CreateModal` route from `frontend/src/App.tsx` into `frontend/src/screens/create/CreateModalScreen.tsx`. The existing 32-line component body was compared against the previous App.tsx implementation and is byte-equivalent after normalizing only `export default`; the existing route ID and route dispatch remain unchanged. The four existing menu entries, icons, descriptions, CORE badge, theme tokens, styling, close-to-Home action and destination routes are covered by two new regression tests. No visual redesign or navigation item was added.

The extraction also removed App.tsx's now-unused Pill import. A pre-existing Settings ownership assertion had incorrectly required that import to remain in App.tsx even though `SettingsScreen.tsx` imports and owns Pill directly. The assertion now checks the actual Settings module dependency instead of preserving a stale file-location assumption.

- **Frontend Build:** [run 43819731996](https://github.com/apexstudying-cmd/prepza/actions/runs/43819731996) PASS on exact SHA `38e656e6670bbafcc5f22233210c8f3183e22269`: 190 frontend source/transform/module contracts passed; 5 offline Library tests passed; functional-wiring and ORM/schema audits, TypeScript, service-worker validation and production Vite build passed.
- **PostgreSQL Backup Restore Rehearsal:** [run 43819732082](https://github.com/apexstudying-cmd/prepza/actions/runs/43819732082) PASS on the same SHA. Existing-database upgrade/data preservation and PostgreSQL custom-format dump/restore both passed, including restored-data application smoke testing.
- **Study Hub Runtime Regression:** [run 43819732154](https://github.com/apexstudying-cmd/prepza/actions/runs/43819732154) PASS.
- **Release Browser/Cross-System Regression:** [run 43819732136](https://github.com/apexstudying-cmd/prepza/actions/runs/43819732136) PASS on exact SHA `38e656e6670bbafcc5f22233210c8f3183e22269`. The production image, disposable PostgreSQL/Redis, Alembic/SQL ledger, phone/tablet responsive checks, Shop buyer/seller/admin journeys, B2B browser-to-ledger regression, full disposable PostgreSQL QA (**100 passed, 0 failed, 3,549 warnings**), online/offline Study Hub lifecycle, generated-artifact replay, screenshot upload and cleanup all passed. The offline journey verified podcast audio Blob replay, multiple documents surviving reload, Summary/Flashcards/Practice Questions/Mind Maps reopening offline, and zero generation POSTs during replay. Screenshot artifact [14204415875](https://github.com/apexstudying-cmd/prepza/actions/runs/43819732136/artifacts/14204415875) contains 17 images.
- **Other triggered workflows:** all 17 triggered workflows succeeded on the exact code SHA. StudyHub Library Flow [run 43819732065](https://github.com/apexstudying-cmd/prepza/actions/runs/43819732065) was skipped by path condition and is not counted as a pass.

PR #79 remains open and draft. The previous exact candidate `76c5508514e9fdd4e396c600a5566dc4ff07a257` separately passed full Release Browser [43817434101](https://github.com/apexstudying-cmd/prepza/actions/runs/43817434101) and PostgreSQL Backup Restore [43817434005](https://github.com/apexstudying-cmd/prepza/actions/runs/43817434005), but that adjacent-SHA evidence is not substituted for the pending full regression on `38e656e`. Overall release remains BLOCKED by provider, retrieval/citation, monitoring, B2B viewability and deployment gates. No live provider, production data, paid service, deployment or billable GPU operation was used.


## 2026-11-16 — Remaining inline route ownership audit

After the exact-head CreateModal extraction and full regression pass, I scanned the current App.tsx route switch against its component declarations and navigation call sites. The only remaining inline component rendered by the route switch is `EduUploadForm` (34 lines). It is still present in the `Screen` union, route dispatch and BottomNav home grouping. No current code calls `setScreen('edu-upload-form')`, but `useAppNavigation` restores its `screenStack` from sessionStorage, so a previously persisted stack can still reopen this route. Preserve it and extract it with the existing `TopBar` injected as a typed prop; do not remove the route or change its form UI. `DocumentStudyScreen` remains an unmounted legacy declaration: the `document-study` route dispatches to `DocumentStudyHubScreen`, so it is not extracted as part of this pass.


## 17 November 2026 — persisted education-upload route extraction (PR #79)

Code head: `4a5cfc10b4e20e308436f5f64f9bbf235be0f243`.

The compatibility-reachable `EduUploadForm` screen moved from `frontend/src/App.tsx` to `frontend/src/screens/upload/EduUploadFormScreen.tsx`. Its existing component body (local content-type state, six choices, three fields, layout, inline styling, injected TopBar/back action and Upload destination) compares byte-for-byte after ignoring only trailing blank lines. App retains the route ID and dispatch; the Screen union, BottomNav Home grouping and sessionStorage-restored navigation stack remain unchanged. No UI redesign, new navigation item, Home Quick Action, API call or business rule was introduced. App.tsx is now 2,066 lines.

The first implementation candidate `4ed0420c1a8067009d2d2f8a636f82a99d92f486` exposed two defects: an import insertion shifted the offsets used to remove the old component, leaving part of its JSX in App.tsx; and the new test treated the already-loaded `NAVIGATION` source string as a Path. TypeScript and the source-contract test failed on that candidate. Both defects were corrected in `4a5cfc10b4e20e308436f5f64f9bbf235be0f243`; no failing test was removed, weakened or skipped.

- **Frontend Build:** [run 44031976544](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976544) PASS on exact SHA `4a5cfc10b4e20e308436f5f64f9bbf235be0f243`: 192 frontend source/transform/module tests passed; 5 offline Library tests passed; functional-wiring and ORM/schema audits, TypeScript, service-worker validation and production Vite build passed.
- **Release Browser and Cross-System Regression:** [run 44031976661](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976661) PASS on the same SHA: production image, disposable PostgreSQL/Redis, Alembic migrations and SQL ledger; phone-small (360x800), phone-standard (390x844) and tablet-portrait (768x1024); Shop buyer/seller/admin journeys; B2B browser-to-ledger; **100 PostgreSQL QA tests passed / 0 failed / 3,549 warnings**; online/offline Study Hub lifecycle and generated-artifact replay; screenshot upload and disposable-service cleanup. Offline replay confirmed multiple documents and all four generated material types survive reload and reopen offline, cached podcast audio Blob playback works, and replay makes no generation POST requests. Screenshot artifact [14305199157](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976661/artifacts/14305199157).
- **PostgreSQL Backup Restore Rehearsal:** [run 44031976660](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976660) PASS on the same SHA: existing-database upgrade/data preservation and PostgreSQL custom-format dump/restore, including restored-data application smoke test.
- **Other workflow inventory:** 17 triggered workflows succeeded on this exact SHA. StudyHub Library Flow [run 44031976586](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976586) was SKIPPED by path condition and is not counted as a pass.

The exact-head candidate has no remaining active inline screen component in the App route switch. The unmounted legacy `DocumentStudyScreen` remains untouched. Backend route decomposition is not complete: payment history, Paystack callback/webhook and student subscription plans/status/upgrade routes still need dependency/contract mapping. Overall release remains **BLOCKED** by provider verification, retrieval/citation review, external monitoring/request-ID delivery, independently verified B2B viewability, Home/PWA sign-off and deployment authorization. No live provider, production data, paid infrastructure, deployment or billable GPU work was used.


## 2026-11-17 — student subscription route extraction (PR #79)

**Application-code commit:** `f42d447ddde2c5c72100884f83c2358c6e163535`.

Moved only the three student subscription route handlers from `app.py` into `student_subscription_routes.py`, registered through `route_registry.py` at the former subscription route location. Existing route names, paths, methods and registration order are preserved. The module receives the current User/Payment models, DB, limiter, client-address helper, CSRF guard, subscription-status helper, Paystack initializer and student-order helper mapping as explicit dependencies.

New `tests/test_student_subscription_routes_contract.py` covers exact GET/POST route map, rate-limit and CSRF decoration, admin-configured plan response fields, unauthenticated status/upgrade behavior, status payload, pending-checkout recovery (no second provider initialization), successful mocked checkout/payment/order snapshot, and invalid/unavailable/unconfigured plan responses. `tests/test_backend_route_registry_contract.py` protects the app registration point and dependency forwarding. Backend CI compiles the new module and runs both suites.

- **Backend Shared Extension Contract:** [run 44035476830](https://github.com/apexstudying-cmd/prepza/actions/runs/44035476830) PASS.
- **Frontend Build:** [run 44035476389](https://github.com/apexstudying-cmd/prepza/actions/runs/44035476389) PASS, including launch-wiring/schema audits, TypeScript and production build.
- **PostgreSQL Backup Restore Rehearsal:** [run 44035476520](https://github.com/apexstudying-cmd/prepza/actions/runs/44035476520) PASS; existing database upgrade/data preservation and custom-format restore jobs both passed.
- **Release Browser/Cross-System Regression:** [run 44035476605](https://github.com/apexstudying-cmd/prepza/actions/runs/44035476605) IN_PROGRESS at the time of this record. Full responsive, Shop, B2B, PostgreSQL QA and offline-artifact results on this exact SHA are not claimed until it completes.
- **Workflow inventory:** 16 succeeded, 1 in progress, 1 skipped by path condition.

The extraction did not move or modify `student_subscription_billing.py`, `sync_paystack_payment_status`, Paystack callback/webhook handling, payment history, the subscription plan configuration service, or any UI. No provider request or payment was initiated. Overall release remains BLOCKED.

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

## 2026-11-19 — subscription billing registration repair and exact-head regression

Candidate code head: `e094830e323e9993c2b2dbef6844f9105a4b5523` on the existing PR #79 branch.

Source-history inspection found that `student_subscription_billing.py` had been truncated: `register_student_subscription_billing` ended inside the refund-quote route and returned no handler map. This left `_student_subscription_billing` as `None` at app registration and removed the original refund-request, cancellation and admin-refund route registrations. The missing tail was restored from historical commit `a86b1fc90c1d73b57e345100c13e11250e66d6fa`, retaining the current module's later schema-ownership and race-safe-upsert changes. No payment/refund API was called.

Added `test_student_subscription_billing_registration_and_webhook_dispatch_contract` to `tests/test_local_qa_real_world.py`. It protects the returned handler map, restored route map, missing-secret 503, `subscription.create`, subscription lifecycle events, all five refund event dispatches, recurring-charge fallback and unknown-event acknowledgement. **This new regression test is NOT_TESTED on this candidate**, because Release Browser failed before the full PostgreSQL QA step.

- Frontend Build [44472584288](https://github.com/apexstudying-cmd/prepza/actions/runs/44472584288): PASS.
- Backend Shared Extension Contract [44472584299](https://github.com/apexstudying-cmd/prepza/actions/runs/44472584299): PASS.
- Student Contract Validation [44472584308](https://github.com/apexstudying-cmd/prepza/actions/runs/44472584308): PASS.
- Admin Route Contract [44472584408](https://github.com/apexstudying-cmd/prepza/actions/runs/44472584408): PASS.
- PostgreSQL Backup Restore [44472584319](https://github.com/apexstudying-cmd/prepza/actions/runs/44472584319): PASS.
- Release Browser [44472584583](https://github.com/apexstudying-cmd/prepza/actions/runs/44472584583): FAIL at `scripts/test_browser_shop_journeys.py`; responsive phone/tablet checks passed, but the buyer's POST to `/chats/<id>/messages` returned 403 `Missing or invalid CSRF token`. B2B, full PostgreSQL QA and offline/generated-artifact journeys were SKIPPED.
- Workflow inventory: 16 succeeded, 1 failed, 1 skipped (StudyHub Library Flow [44472584302](https://github.com/apexstudying-cmd/prepza/actions/runs/44472584302)).

Do not count the new billing regression as PASS until it executes on an exact passing head. No UI styling/navigation, KES 100/30-day listing rule, production data, live provider, payment, payout, deployment, paid service or billable GPU work changed.

## 2026-11-19 — subscription refund-request route repair and exact-head regression (PR #79)

On exact code head `7d12cbfebbc2bf48f501cb25ad2f3d979aae4631`, the existing refund request body had been placed inside GET `/subscription/refund-quote`. This both made the GET handler mutate refund state and left POST `/subscription/refund-request` unregistered. The previous exact-head Release Browser run [44474023200](https://github.com/apexstudying-cmd/prepza/actions/runs/44474023200) passed Shop buyer/seller/admin and B2B journeys, then exposed the missing refund-request route in full PostgreSQL QA. The earlier Shop 403 on candidate `e094830` did not reproduce on the later browser runs.

Commit [7d12cbf](https://github.com/apexstudying-cmd/prepza/commit/7d12cbfebbc2bf48f501cb25ad2f3d979aae4631) restores the original API split: GET quote is read-only and returns the quote; POST request is separately registered with the existing CSRF guard, authenticated session, payment/plan validation, duplicate-request check, upsert and 201 response. Added `tests/test_student_subscription_billing_contract.py` covers route methods, read-only GET, 401, CSRF rejection, persisted fields and duplicate 409. No payment provider call was made and no frontend/UI file changed.

- Backend Shared Extension Contract [44475284636](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284636): PASS, 96 tests.
- Frontend Build [44475284756](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284756): PASS, 192 source/module + 5 offline Library tests, TypeScript and production build; AdminSection boundary tests included.
- Release Browser [44475284585](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284585): PASS; responsive phone/tablet, Shop buyer/seller/admin journeys, B2B browser-to-ledger, **101 PostgreSQL QA tests**, Study Hub offline lifecycle, generated materials and podcast audio replay.
- PostgreSQL Backup Restore [44475284651](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284651): PASS; existing database upgrade/data preservation and custom-format backup/restore both passed.
- AI Economics [44475284794](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284794): 81 passed; E2EE Security [44475284746](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284746): 16 passed.
- 17 triggered workflows succeeded; StudyHub Library Flow [44475284566](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284566) was skipped by path condition.
- Responsive screenshot artifact: [14506038883](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284585/artifacts/14506038883).

The earlier Shop CSRF failure did not recur in the later exact-head Shop browser journeys. Automated Shop flows now pass, but Paystack sandbox and R2 provider operations remain NOT_TESTED. B2B browser-to-ledger passes, but independent server-side verification of the 50%-visible/1.5-second dwell condition remains open. Architecture refactor remains incomplete: characterize the shared Paystack callback/webhook and recover the missing ambassador-transfer helper contract before moving that boundary. Retrieval/index/citation review, external monitoring/request-ID delivery, Home/PWA sign-off and deployment authorization remain open. Release remains **BLOCKED**; PR #79 remains draft/unmerged.


## 2026-11-19 — ambassador transfer call-boundary characterization

Code/test commit [19a4c73](https://github.com/apexstudying-cmd/prepza/commit/19a4c7376bfa775b42c109ab3444683b3f0f1615) adds `test_ambassador_transfer_routes_delegate_to_mocked_provider_boundary` to `tests/test_local_qa_real_world.py` and records it in `qa/release_manifest.json`.

The test uses only injected mocks in the disposable PostgreSQL environment. It verifies:
- Admin payout approval delegates to `initiate_paystack_transfer(payout)` and records the returned transfer reference.
- Admin status synchronization delegates to `sync_paystack_transfer_status(payout)`.
- Signed `transfer.success`, `transfer.failed` and `transfer.reversed` webhooks dispatch the corresponding status to `_apply_paystack_transfer_result(payout, status)`.
- The fake apply handler is state-neutral; no paid/rejected/pending transition is asserted or invented.

Historical inspection: `admin_reconciled_ambassadors.py` first appeared in [54108e7](https://github.com/apexstudying-cmd/prepza/commit/54108e732958c2907dab28b97082d9ba0717965c). Its parent `a478144028dac084fd21d6fbdb047be29f7702f2` already contained the webhook reference but no helper definitions; the current source tree also contains only call sites. Model comments specify a reusable Paystack recipient code and transfer-reference lookup, but not failure/reversal money-state behavior. Therefore the mock test protects the integration seam only; it does not make transfers operational.

Exact-head CI on `19a4c7376bfa775b42c109ab3444683b3f0f1615`:
- Backend Shared Extension Contract [44479377130](https://github.com/apexstudying-cmd/prepza/actions/runs/44479377130): PASS, 96 tests.
- Frontend Build [44479377187](https://github.com/apexstudying-cmd/prepza/actions/runs/44479377187): PASS, 192 source/module tests + 5 offline Library tests, TypeScript and production Vite build.
- Release Browser [44479377175](https://github.com/apexstudying-cmd/prepza/actions/runs/44479377175): PASS, **102 PostgreSQL QA tests, 0 failures**; responsive phone/tablet, Shop buyer/seller/admin, B2B browser-to-ledger, Study Hub offline and generated-material/podcast replay all passed.
- PostgreSQL Backup Restore [44479377074](https://github.com/apexstudying-cmd/prepza/actions/runs/44479377074): PASS, existing-database upgrade/data preservation and custom-format restore.
- Workflow inventory: 17 triggered workflows succeeded; StudyHub Library Flow [44479377186](https://github.com/apexstudying-cmd/prepza/actions/runs/44479377186) was SKIPPED by path condition.

Disposition: mocked route/webhook delegation test PASS; actual transfer recipient creation, transfer API call, verification, retry/deduplication and success/failure/reversal state transitions remain NOT_TESTED. No provider credentials were used and no live transfer occurred.


## 2026-11-20 — administrative audit-log route extraction and exact-head regression (PR #79)

The existing GET `/admin/audit-logs` handler moved from `app.py` into `admin_audit_routes.py`. `route_registry.py` forwards the existing database, `AuditLog` and `User` models plus the same `require_admin` guard. The registry call remains at the original point after `log_admin_action` and before `register_control_feature_routes`. The route keeps its GET method and endpoint name, 30-day default and 1–365-day clamp, actor/action/target filters, newest-first ordering, 50-row pagination, actor email, JSON-or-string details parsing and response shape.

The new Flask/SQLite contract covers the exact route map and authorization outcomes (anonymous 401; ordinary and suspended admin 403; persisted admin allowed), query filters, descending order, page boundaries and serialized details. The route-registry contract verifies explicit dependency forwarding and original registration order. The backend workflow compiles the new route module and executes the new tests on PR and main-push paths.

An initial test run on intermediate commit `8edc15c` failed because the test fixture gave two entries equal timestamps and expected deterministic tie ordering. That was a fixture defect, not a production route failure. The fixture now uses distinct timestamps; the production `ORDER BY created_at DESC` behavior was preserved without adding an unrequested tie-breaker.

**Exact application-code head:** [a5d17da6478333803966f263669db44d156d9c82](https://github.com/apexstudying-cmd/prepza/commit/a5d17da6478333803966f263669db44d156d9c82)

- Backend Shared Extension Contract [44686577859](https://github.com/apexstudying-cmd/prepza/actions/runs/44686577859): PASS — **100 passed, 6 warnings**; new route and registry contracts included.
- Frontend Build [44686577881](https://github.com/apexstudying-cmd/prepza/actions/runs/44686577881): PASS — **192 source/module + 5 offline Library tests**; TypeScript, production Vite build, launch-wiring and architecture audits passed.
- Release Browser/Cross-System Regression [44686577870](https://github.com/apexstudying-cmd/prepza/actions/runs/44686577870): PASS — **102 PostgreSQL QA tests, 0 failures, 3,557 warnings**; production image, disposable PostgreSQL/Redis, Alembic and controlled migration ledger, phone/tablet responsive checks, Shop buyer/seller/admin browser journeys, B2B browser-to-ledger, Study Hub offline lifecycle and generated-material/podcast offline replay passed. Responsive screenshot artifact: [14606388788](https://github.com/apexstudying-cmd/prepza/actions/runs/44686577870/artifacts/14606388788).
- PostgreSQL Backup Restore Rehearsal [44686577998](https://github.com/apexstudying-cmd/prepza/actions/runs/44686577998): PASS — both existing-database upgrade/data preservation and custom-format backup/restore jobs passed.
- Workflow inventory: **17 triggered workflows succeeded;** StudyHub Library Flow [44686577858](https://github.com/apexstudying-cmd/prepza/actions/runs/44686577858) was SKIPPED by path condition and is not counted as a pass.

No UI, navigation, API payload, authorization rule, database schema, Shop business rule, payment behavior, provider call, production data or deployment changed. The new route boundary is PASS. The broader architecture refactor remains incomplete; ambassador transfers and external providers remain NOT_TESTED, and release remains BLOCKED.


## 20 November 2026 — Library screen module-ownership test correction and exact-head regression

Main's latest commit `7922fa0d27fb275382e9fa4f46bfe4f242acdcf3` was a test-only correction: the Library material helper import is owned by `LibraryScreen.tsx`, not `App.tsx`. The PR #79 branch was one commit behind main, so the same assertion was applied to `tests/test_library_screen_module_contract.py` in code commit [`a48aefc`](https://github.com/apexstudying-cmd/prepza/commit/a48aefc81fa9f3f58d1d0ba9e7a3dbd04285c00e). It now checks `from '../../lib/library'` in the screen module. No production source, UI, API, navigation, styling or runtime behavior changed.

Exact application-code/test head `a48aefc81fa9f3f58d1d0ba9e7a3dbd04285c00e`:
- Backend Shared Extension Contract [44688623735](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623735): PASS — 100 tests, 6 warnings.
- Frontend Build [44688623559](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623559): PASS — 192 source/module tests and 5 offline Library tests; TypeScript, production Vite build, screen/offline/calling audits and launch-wiring audit passed.
- Release Browser/Cross-System Regression [44688623523](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623523): PASS — 102 PostgreSQL QA tests, 0 failures; production image, disposable PostgreSQL/Redis, Alembic and controlled migration ledger, phone/tablet responsive checks, Shop buyer/seller/admin journeys, B2B browser-to-ledger, Study Hub offline lifecycle, 12 generated-material replays and podcast audio Blob replay passed. The suite emitted 3,557 warnings, primarily existing deprecations. Screenshot artifact [14607827213](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623523/artifacts/14607827213).
- PostgreSQL Backup Restore Rehearsal [44688623724](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623724): PASS — existing-database upgrade/data preservation and PostgreSQL 17 custom-format backup/restore.
- Admin Route Contract [44688623534](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623534), Study Hub Runtime [44688623671](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623671), E2EE Chat [44688623554](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623554), B2B contract [44688623637](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623637), and the remaining triggered workflows: PASS.
- Workflow inventory: 17 triggered workflows succeeded; StudyHub Library Flow [44688623679](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623679) was SKIPPED by path condition and is not counted as a pass.

Disposition: Library module-ownership assertion PASS; frontend TypeScript/production build PASS; backend contract PASS; full responsive, Shop, B2B, PostgreSQL, Study Hub and artifact regression PASS. StudyHub Library Flow was SKIPPED by its path condition. Existing Shop provider operations (Paystack sandbox and R2 object/header verification) remain NOT_TESTED; Shop remains IN_PROGRESS and release remains BLOCKED.

## 21 November 2026 — Paystack browser callback characterization and exact-head regression (PR #79)

The existing browser return route is now characterized before any extraction. `test_paystack_browser_callback_prefers_reference_then_trxref_and_fails_closed` verifies `reference` precedence, `trxref` fallback, the existing SPA success redirect, missing-reference error redirect, and provider-sync exception handling. `qa/release_manifest.json` includes the test anchor and focused command. Production code was not changed.

Exact code/test head `d7d1b3225cb1fe1357fb5f63efda6c37bf0b52d8`:
- Frontend Build [44874469107](https://github.com/apexstudying-cmd/prepza/actions/runs/44874469107): PASS — 192 source/module tests + 5 offline Library tests, TypeScript, production build and architecture/launch-wiring audits.
- Backend Shared Extension Contract [44874469119](https://github.com/apexstudying-cmd/prepza/actions/runs/44874469119): PASS — 100 tests (6 warnings).
- Release Browser [44874469205](https://github.com/apexstudying-cmd/prepza/actions/runs/44874469205): PASS — 111 PostgreSQL QA tests, 0 failures (3,557 warnings); production image, disposable PostgreSQL/Redis and migrations, phone/tablet responsive checks, Shop buyer/seller/admin, B2B browser-to-ledger, Study Hub offline lifecycle, generated-material replay and podcast audio Blob replay passed.
- PostgreSQL Backup Restore [44874469196](https://github.com/apexstudying-cmd/prepza/actions/runs/44874469196): PASS — existing-database upgrade/data preservation and PostgreSQL 17 custom-format backup/restore.
- 17 triggered workflows succeeded; StudyHub Library Flow [44874469268](https://github.com/apexstudying-cmd/prepza/actions/runs/44874469268) was SKIPPED by path condition.
- Screenshot artifact: [14694698935](https://github.com/apexstudying-cmd/prepza/actions/runs/44874469205/artifacts/14694698935).

The browser callback remains in `app.py`; this is characterization, not extraction. The shared Paystack webhook remains inline because transfer helper definitions and failure/reversal money-state semantics are still unresolved. Provider tests remain mocked; no live Paystack request, payout, production data or deployment was used. Release remains BLOCKED.


## 2026-11-21 — Paystack browser callback extraction and exact-head verification

The previously characterized GET `/payment/paystack/callback` has now been moved from `app.py` into `paystack_callback_routes.py`, registered through `route_registry.py` at the original registration point. The registrar receives the existing payment-status synchronizer explicitly; the app passes a late-bound wrapper so existing request-time test injection remains intact. The route path, GET method, endpoint name, `reference`-before-`trxref` selection, missing-reference behavior, provider exception handling, status forwarding and SPA redirect are preserved. The webhook remains inline and was not changed. No live payment, payout, production data or deployment was performed.

Exact PR #79 head `e768ced975c62ba8d2aea7deeeabddf66cfa0386`:
- Backend Shared Extension Contract [44890448239](https://github.com/apexstudying-cmd/prepza/actions/runs/44890448239): PASS — Python compilation and backend boundary/compatibility tests.
- Frontend Build [44890448103](https://github.com/apexstudying-cmd/prepza/actions/runs/44890448103): PASS — TypeScript and production frontend build plus source/module and launch-wiring checks.
- Release Browser and Cross-System Regression [44890448099](https://github.com/apexstudying-cmd/prepza/actions/runs/44890448099): PASS — full release browser and cross-system suite.
- PostgreSQL Backup Restore Rehearsal [44890448130](https://github.com/apexstudying-cmd/prepza/actions/runs/44890448130): PASS — existing-database upgrade/data preservation and disposable custom-format backup/restore.
- Workflow inventory: 17 triggered workflows succeeded. StudyHub Library Flow [44890448198](https://github.com/apexstudying-cmd/prepza/actions/runs/44890448198) was SKIPPED by its path condition and is not counted as passing.

Next architecture work is not another payment-state rewrite. Keep the shared webhook in `app.py` until the absent `initiate_paystack_transfer`, `sync_paystack_transfer_status` and `_apply_paystack_transfer_result` implementations and their failure/reversal/idempotency semantics are recovered or specified. Do not invent money-state transitions or initiate payouts. Then continue with the remaining document/generation and base-chat boundaries using focused behavior contracts before extraction. Release remains BLOCKED; PR #79 remains draft and unmerged.


## 2026-11-22 — PR #79 stale-CSRF browser fixture repair and exact-head regression

The Release Browser run on intermediate head `9042e7b5e5fa9fe1a35245e8d57ee3d61ae1cfc9` stopped in the Shop buyer journey before message send because the fixture assertion read the wrong window property and expected the post-send count before sending. This was a test harness ordering/name defect. Commit [2627b210](https://github.com/apexstudying-cmd/prepza/commit/2627b21020b2841fc9ab8974ac6fca0581ad624b) now verifies the actual init-script counter is zero before send; the later assertions still require one injected stale-CSRF request and a 403 followed by the successful message response. The production retry remains limited to CSRF-specific 403 errors.

Exact application-code/test head `2627b21020b2841fc9ab8974ac6fca0581ad624b` on 2026-11-22:

- Frontend Build [44995165021](https://github.com/apexstudying-cmd/prepza/actions/runs/44995165021): **PASS** — 192 frontend source/module tests and 5 offline Library tests; TypeScript, production Vite build, screen/offline/calling audits and launch-wiring audit passed.
- Backend Shared Extension Contract [44995164973](https://github.com/apexstudying-cmd/prepza/actions/runs/44995164973): **PASS** — 102 tests, 6 warnings.
- Release Browser and Cross-System Regression [44995164976](https://github.com/apexstudying-cmd/prepza/actions/runs/44995164976): **PASS** — 111 PostgreSQL QA tests, 0 failures (3,557 warnings); production image, disposable PostgreSQL/Redis, Alembic and SQL migration ledger, responsive phone-small (360x800), phone-standard (390x844), tablet-portrait (768x1024), Shop buyer/seller/admin, B2B browser-to-ledger, Study Hub offline lifecycle, generated-material replay and podcast audio Blob replay all passed.
- PostgreSQL Backup Restore Rehearsal [44995164982](https://github.com/apexstudying-cmd/prepza/actions/runs/44995164982): **PASS** — populated prior-revision database upgrade preserved document/material rows and verified the current schema; PostgreSQL 17 custom-format backup restored into a separate disposable database and passed application smoke checks.
- Workflow inventory: **17 triggered workflows succeeded; 1 path-conditioned StudyHub Library Flow was SKIPPED** ([44995164917](https://github.com/apexstudying-cmd/prepza/actions/runs/44995164917)). The skipped workflow is not counted as a pass.
- Responsive screenshot artifact: [14742778901](https://github.com/apexstudying-cmd/prepza/actions/runs/44995164976/artifacts/14742778901).

The Shop browser run specifically passed the buyer in-app message path after one injected stale-CSRF 403 and exactly one successful retry. Seller listing/pause/sold and admin moderation/payment-review paths passed. B2B browser-to-ledger checks passed, including offscreen/offline no-charge, continuous-visibility qualification, lost-response UUID replay and duplicate-click protection.

Disposition: the ChatDetail stale-CSRF recovery path, Shop buyer/seller/admin browser journeys, responsive checks, B2B browser-to-ledger, 111-case PostgreSQL QA, Study Hub offline lifecycle, generated-material/podcast replay and populated-database/backup-restore rehearsal are **PASS** on the exact code/test head. StudyHub Library Flow is **SKIPPED** by path condition, not passed. Live Paystack/R2/SES/OpenAI/audio provider checks, ambassador payout semantics, retrieval/citation review, external monitoring, independent B2B viewability, human Home/PWA review and production deployment remain **NOT_TESTED / IN_PROGRESS / BLOCKED** as recorded in `qa/release_status.json`. Overall release remains **BLOCKED**.


## 23 November 2026 — E2EE key-backup route extraction and exact-head regression (PR #79)

The existing POST and GET `/keys/backup` handlers moved from `app.py` into `e2ee_key_backup_routes.py`. `route_registry.py` forwards the existing database, `UserKey` model and `require_csrf` decorator. Registration remains at the original location in `app.py`, before the Library routes. Endpoint names (`upload_key_backup`, `get_key_backup`), paths, methods, CSRF decorator order, session lookup, ownership scope, ciphertext/salt validation, size limits, error messages, database commit and JSON payloads are preserved. The legacy public-key helper functions remain in `app.py`; they are not active HTTP handlers and were not changed.

The new Flask/SQLite runtime contract verifies the exact route map, anonymous GET 401, POST CSRF 403, authenticated POST without a user 401, per-account backup isolation, missing-backup and missing-identity 404s, required fields, ciphertext/salt limits, upload persistence and download response. The route-registry contract verifies explicit dependency forwarding, module ownership and registration order. The backend workflow now compiles the new module and runs both new test files on PR and main-push paths. `qa/release_manifest.json` traces the route and runtime test.

**Exact application-code/test head:** [a7ef49122a69da11aec0db1ad42acbb3dd9f0785](https://github.com/apexstudying-cmd/prepza/commit/a7ef49122a69da11aec0db1ad42acbb3dd9f0785)

- Backend Shared Extension Contract [45123976442](https://github.com/apexstudying-cmd/prepza/actions/runs/45123976442): PASS — **106 passed, 13 warnings**; includes the new route runtime and registry contracts.
- E2EE Chat Validation [45123976473](https://github.com/apexstudying-cmd/prepza/actions/runs/45123976473): PASS — **16 passed, 7 warnings**; E2EE identity, realtime/chat regressions and frontend build passed.
- E2EE Security Regression [45123976542](https://github.com/apexstudying-cmd/prepza/actions/runs/45123976542): PASS — E2EE security/lifecycle invariants and realtime runtime regression passed.
- Frontend Build [45123976511](https://github.com/apexstudying-cmd/prepza/actions/runs/45123976511): PASS — **192 source/module tests + 5 offline Library tests**; TypeScript, production Vite build, screen-loading, offline/calling architecture, PWA and launch-wiring audits passed. The existing AdminSection dispatcher/controller/render-only view contracts are included.
- Release Browser/Cross-System Regression [45123976603](https://github.com/apexstudying-cmd/prepza/actions/runs/45123976603): PASS — **111 PostgreSQL QA tests, 0 failures, 3,557 warnings**; disposable PostgreSQL/Redis, Alembic and controlled migration ledger, phone/tablet responsive checks, Shop buyer/seller/admin journeys, B2B browser-to-ledger, Study Hub offline lifecycle, generated-material replay and podcast audio Blob replay passed.
- PostgreSQL Backup Restore Rehearsal [45123976525](https://github.com/apexstudying-cmd/prepza/actions/runs/45123976525): PASS — existing-database upgrade/data preservation and PostgreSQL 17 custom-format backup/restore passed.
- Workflow inventory: **17 triggered workflows succeeded;** StudyHub Library Flow [45123976623](https://github.com/apexstudying-cmd/prepza/actions/runs/45123976623) was SKIPPED by path condition and is not counted as a pass.
- Responsive screenshot artifact: [14795455524](https://github.com/apexstudying-cmd/prepza/actions/runs/45123976603/artifacts/14795455524).

The extraction changes no UI, navigation, public API, database schema, E2EE cryptographic protocol, Shop rule, payment flow, provider operation or production data. `app.py` is now 5,715 lines (45 inline route decorators); `frontend/src/App.tsx` remains 2,066 lines. The architecture refactor remains incomplete. The next backend review is the remaining document/generation and base-chat route/service dependency map. Release remains BLOCKED; live provider staging, missing ambassador transfer semantics, retrieval/citation accuracy, independent B2B viewability, external monitoring, human Home/PWA sign-off and deployment authorization remain open.


## 24 November 2026 — base-chat read-route extraction and exact-head CI status (PR #79)

The existing GET `/chats/<int:conversation_id>` and GET `/chats/<int:conversation_id>/messages` handlers were moved into `chat_read_routes.py`. `route_registry.py` forwards the existing `Message` model, `CHAT_PAGE_SIZE`, `_get_chat_or_404` membership guard and two existing serializers. The registrar is called immediately after `create_chat`, preserving the original route-registration position. Endpoint names, paths, GET methods, session authentication, membership-scoped 404 behavior, detail/message payloads, optional `before_id`, descending `(created_at, id)` ordering, page limit and chronological response order remain unchanged. No chat write, attachment, realtime, E2EE, frontend, UI, navigation or schema code changed.

Four focused Flask tests cover route/method identity, anonymous 401, membership guard, serialized detail, message order and page limit, query filtering, explicit dependency forwarding and registration position. The backend workflow compiles the module and runs this test file on pull requests and main pushes.

**Exact application-code/test head:** [9afc1eee078042c765d3ea48eb25ec78173830df](https://github.com/apexstudying-cmd/prepza/commit/9afc1eee078042c765d3ea48eb25ec78173830df)

- Backend Shared Extension Contract [45338511183](https://github.com/apexstudying-cmd/prepza/actions/runs/45338511183): **PASS — 110 tests, 13 warnings**, including module compilation and the four new Flask contracts.
- Frontend Build [45338511029](https://github.com/apexstudying-cmd/prepza/actions/runs/45338511029): **PASS — 192 source/module tests + 5 offline Library tests**, TypeScript, production Vite build, screen/offline/calling/PWA and launch-wiring audits.
- E2EE Chat Validation [45338510869](https://github.com/apexstudying-cmd/prepza/actions/runs/45338510869): **PASS** — E2EE/realtime/chat contracts and frontend build.
- E2EE Security Regression [45338510763](https://github.com/apexstudying-cmd/prepza/actions/runs/45338510763): **PASS**.
- PostgreSQL Backup Restore Rehearsal [45338510877](https://github.com/apexstudying-cmd/prepza/actions/runs/45338510877): **PASS** — populated prior-revision database upgrade preserved document/material records; PostgreSQL 17 custom-format backup restored and passed schema/data/Alembic and application smoke checks.
- Workflow inventory at documentation time: **16 triggered workflows succeeded, one path-conditioned StudyHub Library Flow was SKIPPED, and Release Browser [45338511095](https://github.com/apexstudying-cmd/prepza/actions/runs/45338511095) was IN_PROGRESS**. The full browser/cross-system gate is not marked PASS on this head until that run completes.

The previous exact code head `a7ef491` passed 111 PostgreSQL QA tests, responsive phone/tablet checks, Shop buyer/seller/admin, B2B browser-to-ledger and offline/generated-artifact journeys. That evidence is not silently transferred to `9afc1eee` while its Release Browser run is still running. The release ledger remains BLOCKED; live provider checks, retrieval/citation review, independent B2B viewability, external monitoring, human Home/PWA sign-off and deployment authorization remain open.

## 26 November 2026 — exact PR #79 head reconciliation and document/generation dependency map

Inspected current main, all open PRs, PR #79's complete current metadata/diff, release records, Shop UX/QA records and the exact-head workflow inventory. PR #79 remains the sole open PR, draft and unmerged; branch `refactor/architecture-boundaries-2026-11` currently points to `6f1ef09e15b1f0ae4bf059e70d86518c76be1f2a`. Main remains `7922fa0d27fb275382e9fa4f46bfe4f242acdcf3`; its Library screen test correction is already present in the PR tree. On exact PR head `6f1ef09`, all 17 triggered workflows completed successfully and StudyHub Library Flow was SKIPPED by its path condition (not a pass). Release Browser/Cross-System Regression, Frontend Build, Backend Shared Extension, E2EE, B2B, AI generation, PostgreSQL backup/restore and remaining triggered checks are terminal-success. See the exact commit's [workflow inventory](https://github.com/apexstudying-cmd/prepza/commit/6f1ef09e15b1f0ae4bf059e70d86518c76be1f2a/checks).

Document/generation dependency inspection found that the native reader routes are already module-owned by `document_reader_routes.py`; do not duplicate that boundary. The remaining exact-artifact GET `/documents/<document_id>/materials/<material_id>` is still in `app.py`. It depends on the login guard, session identity, `Document` and `GeneratedMaterial` models, `_can_study_document`, JSON payload decoding, and the private/shared scope-owner invariants. Generation POST routes additionally share quota/entitlement, requested-material resolution, job persistence/recovery, usage/activity accounting and asynchronous dispatch. These are not yet a clean independent route group. Extracting handlers before separating those shared services would risk changing ownership, private artifact visibility, retry semantics or metering. Therefore this run records the dependency map and does not move coupled production handlers. Next safe code work: add focused runtime tests for exact generated-material scope/owner authorization (owner-private, owner-shared, cohort-shared, foreign-private, removed/unavailable document, wrong content, non-ready/empty payload), then extract only the isolated read endpoint with explicit dependencies if those tests can exercise the current behavior unchanged.

No production code, UI, styling, navigation, schema, provider, payment, production data or deployment was changed. Shop architecture/UX and business rules remain unchanged; automated role/responsive evidence is not a substitute for human usability sign-off. Release remains BLOCKED by provider staging, retrieval/index/citation review and controlled backfill, external monitoring delivery, independently verifiable B2B viewability, human Home/PWA sign-off and deployment authorization.


## 2026-11-27 exact-head verification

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


## 2026-12-08 — follower-only direct-chat request lifecycle coverage

Added `test_follower_only_direct_chat_request_direction_acceptance_and_reuse` to `tests/test_local_qa_real_world.py` on PR #79 (code/test commit `8064d51bb4c7fc42e6e1d8744d2d5d504f687779`). The real Flask/disposable-PostgreSQL test covers: a non-follower initiating a direct message to a `who_can_message=followers` recipient; pending status; recipient-only visibility in `/message-requests`; exclusion from accepted `/chats` for both parties; recipient acceptance; and idempotent reuse of the now-accepted direct chat by the original sender. It changes tests only; no production route, authorization, database schema, UI, or chat behavior changed.

**Verification status on `8064d51bb4c7fc42e6e1d8744d2d5d504f687779`: NOT_TESTED.** GitHub Actions returned no workflow runs for this commit at the time of inspection. Do not treat prior green CI on `11e16eb08ef8ab605d178e605ea7e96a5d1b539c` as evidence for this new test. Focused disposable-PostgreSQL execution and exact-head Release Browser/Backend CI are still required.


## 2026-12-08 — isolate follower-only chat lifecycle regression fixture

The first Release Browser run for test commit `8064d51` failed at the initial `POST /chats` assertion: the test expected HTTP 201 (new conversation) but received HTTP 200 (existing conversation reused). The production handler returns 200 only when it finds an active direct conversation for the same participants. The real-world QA suite uses a module-scoped `world` fixture shared across tests, so the test's use of the common student pair allowed earlier chat tests to contaminate this lifecycle scenario. The observed response follows the existing reuse branch; it is not evidence of a production authorization defect.

Corrected the test fixture on `e1be4f8bb047f62548c132218a660873e1ab631f` to create dedicated sender and recipient accounts for this scenario. The assertions still require a fresh pending request (201), recipient-only visibility, accepted-chat exclusion before acceptance, recipient acceptance, and subsequent idempotent reuse (200). No production code, route behavior, UI, navigation, schema, E2EE behavior or product rule changed.

**Verification on `e1be4f8bb047f62548c132218a660873e1ab631f`: NOT_TESTED at documentation time.** The previous Release Browser run [48005228557](https://github.com/apexstudying-cmd/prepza/actions/runs/48005228557) failed only at the shared-fixture-sensitive initial status assertion; its migration, responsive browser, Shop and B2B steps completed, while later online/offline replay was SKIPPED after the QA-suite failure. Backend Shared Extension and the corrected exact-head Release Browser run are required before considering this regression covered. Do not extract the request lifecycle until the corrected runtime test passes.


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

## 2026-12-14 — recipient-side decline and CSRF regression added

Added `test_recipient_can_decline_pending_message_request_and_csrf_is_enforced` to `tests/test_local_qa_real_world.py` in code/test commit [306c4aa](https://github.com/apexstudying-cmd/prepza/commit/306c4aa7dea65d2884a4341a9fbcd3befdda718b). The disposable-database test creates isolated sender, recipient and outsider accounts; verifies a pending follower-restricted request; checks that missing CSRF is rejected (403), an unrelated authenticated participant receives the existing 404, the request remains visible after both rejected attempts, the addressed recipient can decline (200), the conversation is deleted, both request/chat lists are empty, and replaying decline returns the existing 404. Production code and behavior are unchanged.

**Verification on 306c4aa: NOT_TESTED at documentation time.** The pull-request workflow query returned no runs for the exact commit immediately after push. Focused disposable-PostgreSQL execution and exact-head Release Browser/Backend CI remain required. Do not infer a pass from earlier green heads. The chat request lifecycle remains unready for extraction until route registration/dependency forwarding and remaining deletion/unauthorized cases are characterized. Release remains BLOCKED.


## 2026-12-14 — recipient decline/CSRF regression verified on exact PR head

The application/test commit [306c4aa](https://github.com/apexstudying-cmd/prepza/commit/306c4aa7dea65d2884a4341a9fbcd3befdda718b) adds `test_recipient_can_decline_pending_message_request_and_csrf_is_enforced`. It covers an isolated sender, addressed recipient and outsider; missing-CSRF rejection (403); outsider denial (404); request persistence after rejected attempts; recipient decline (200); conversation deletion and empty request/chat lists; and repeated-decline rejection (404). No production handler or behavior changed.

The current PR #79 head [049aca2](https://github.com/apexstudying-cmd/prepza/commit/049aca217af478b462b69b4c8f86d12d6149aa16) is documentation-only on top of that test commit. Its exact `pull_request` workflow inventory has 18 completed runs: **17 PASS, 1 SKIPPED, 0 FAIL, 0 in progress**. StudyHub Library Flow [49230499109](https://github.com/apexstudying-cmd/prepza/actions/runs/49230499109) was skipped by its path condition and is not counted as a pass. Release Browser [49230499028](https://github.com/apexstudying-cmd/prepza/actions/runs/49230499028) passed the disposable PostgreSQL/Redis migration, responsive browser, Shop, B2B, full PostgreSQL QA and online/offline journey steps. Backend Shared Extension [49230499002](https://github.com/apexstudying-cmd/prepza/actions/runs/49230499002), Frontend Build [49230499092](https://github.com/apexstudying-cmd/prepza/actions/runs/49230499092), and PostgreSQL Backup Restore [49230499124](https://github.com/apexstudying-cmd/prepza/actions/runs/49230499124) also passed. This verifies the exact current PR head; the new decline test is included from its code/test ancestor 306c4aa. No separate local command was run.

The decline/CSRF test is now CI-verified, but the request lifecycle is **not ready for extraction**: route-registry dependency forwarding/order and remaining delete/authorization contracts still need focused characterization. Architecture remains IN_PROGRESS; release remains BLOCKED by the other listed gates. No production data, live provider, payout, paid service, merge or deployment was used.


## 2026-12-17 — exact-head workflow record

2026-12-17: Live GitHub verification on exact PR #79 head 3027161e3ba592127ef8803ac61e836dd7c06c58. Pull-request workflow inventory: 18 completed runs; 17 success, 1 skipped (StudyHub Library Flow path condition), 0 failures, 0 in progress. PASS runs: AI economics validation https://github.com/apexstudying-cmd/prepza/actions/runs/49795073630; Student contract validation https://github.com/apexstudying-cmd/prepza/actions/runs/49795073604; E2EE Security Regression https://github.com/apexstudying-cmd/prepza/actions/runs/49795073582; B2B contract validation https://github.com/apexstudying-cmd/prepza/actions/runs/49795073673; Release Browser and Cross-System Regression https://github.com/apexstudying-cmd/prepza/actions/runs/49795073670; AI generation architecture https://github.com/apexstudying-cmd/prepza/actions/runs/49795073701; Prepza control API https://github.com/apexstudying-cmd/prepza/actions/runs/49795073777; Study navigation polish https://github.com/apexstudying-cmd/prepza/actions/runs/49795073566; Student Frontend Contract https://github.com/apexstudying-cmd/prepza/actions/runs/49795073640; PostgreSQL Backup Restore Rehearsal https://github.com/apexstudying-cmd/prepza/actions/runs/49795074380; Frontend Build https://github.com/apexstudying-cmd/prepza/actions/runs/49795073570; Study Hub Runtime Regression https://github.com/apexstudying-cmd/prepza/actions/runs/49795073793; E2EE Chat Validation https://github.com/apexstudying-cmd/prepza/actions/runs/49795073655; Kokoro GPU worker validation https://github.com/apexstudying-cmd/prepza/actions/runs/49795073564; Admin Route Contract https://github.com/apexstudying-cmd/prepza/actions/runs/49795073573; Backend Academic Catalog Route Contract https://github.com/apexstudying-cmd/prepza/actions/runs/49795073619; Backend Shared Extension Contract https://github.com/apexstudying-cmd/prepza/actions/runs/49795073741. StudyHub Library Flow https://github.com/apexstudying-cmd/prepza/actions/runs/49795073742 was SKIPPED, not PASS. PR #79 remains the sole open PR, draft and unmerged, targeting main at 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3. No local test command was run in this evidence reconciliation; this is GitHub Actions evidence only. Architecture remains IN_PROGRESS and release remains BLOCKED. No production data, live provider transaction, payout, paid service, merge or deployment occurred.

Workflow inventory is the full pull_request event response for this SHA. The one skipped workflow is path-conditioned; it is not counted as a pass. No separate local test command was run.


## 2026-12-18 — exact live PR-head verification and release-ledger reconciliation

2026-12-18: Live GitHub verification on exact PR #79 head 3b88e6b80557a7d9d79abde20131adffacf17981. Pull-request workflow inventory: 18 completed runs; 17 success, 1 skipped (StudyHub Library Flow path condition), 0 failures, 0 in progress. PASS run links: Release Browser and Cross-System Regression https://github.com/apexstudying-cmd/prepza/actions/runs/50050003945; Prepza control API https://github.com/apexstudying-cmd/prepza/actions/runs/50050003905; AI generation architecture https://github.com/apexstudying-cmd/prepza/actions/runs/50050004051; PostgreSQL Backup Restore Rehearsal https://github.com/apexstudying-cmd/prepza/actions/runs/50050003950; Frontend Build https://github.com/apexstudying-cmd/prepza/actions/runs/50050003895; Study Hub Runtime Regression https://github.com/apexstudying-cmd/prepza/actions/runs/50050003844; Backend Academic Catalog Route Contract https://github.com/apexstudying-cmd/prepza/actions/runs/50050003938; Admin Route Contract https://github.com/apexstudying-cmd/prepza/actions/runs/50050003971; Kokoro GPU worker validation https://github.com/apexstudying-cmd/prepza/actions/runs/50050003935; E2EE Security Regression https://github.com/apexstudying-cmd/prepza/actions/runs/50050003847; Backend Shared Extension Contract https://github.com/apexstudying-cmd/prepza/actions/runs/50050003941; Student contract validation https://github.com/apexstudying-cmd/prepza/actions/runs/50050003891; AI economics validation https://github.com/apexstudying-cmd/prepza/actions/runs/50050003900; Student Frontend Contract https://github.com/apexstudying-cmd/prepza/actions/runs/50050003936; Study navigation polish https://github.com/apexstudying-cmd/prepza/actions/runs/50050003980; B2B contract validation https://github.com/apexstudying-cmd/prepza/actions/runs/50050004008; E2EE Chat Validation https://github.com/apexstudying-cmd/prepza/actions/runs/50050004226. StudyHub Library Flow https://github.com/apexstudying-cmd/prepza/actions/runs/50050004035 was SKIPPED, not PASS. PR #79 is the sole open PR, draft and unmerged, targeting main at 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3. The six commits after previously documented code/test head 3027161 are documentation-only; compare confirms only qa/release_status.json, docs/NEXT_STEPS.md, docs/qa/actualtest.md, docs/qa/notes.md and docs/architecture/CHAT_WRITE_EXTRACTION_MAP.md changed. Thus this is exact-head GitHub Actions evidence for a documentation-only descendant, not new application-code test coverage. No local tests were run. Architecture remains IN_PROGRESS and release remains BLOCKED. No production data, live provider transaction, payout, paid service, merge or deployment occurred.

The live PR head advanced six commits beyond the prior 2026-12-17 evidence snapshot. A GitHub compare from 3027161e3ba592127ef8803ac61e836dd7c06c58 to this head confirms all six commits are documentation-only; no application source or tests changed in that interval. The 17 successful workflows therefore provide exact-head CI evidence for the unchanged application code plus its documentation descendant, not additional runtime coverage. No separate local test command was run.

The architecture extraction remains IN_PROGRESS. The PR body still identifies remaining Paystack webhook/transfer characterization, absent ambassador transfer helper definitions and money-state semantics, and remaining document/generation/base-chat boundaries. External provider staging, page-text/index invalidation and human citation review, external monitoring delivery/request-ID propagation, independent B2B viewability, human Shop/Home/PWA sign-off, performance and deployment readiness remain open. Keep PR #79 draft and unmerged. No production or provider operation was performed.


## 2026-12-19 — exact PR-head verification and route-boundary inspection

2026-12-19: Exact PR #79 head 8cc36e62dbae23ee3494fd3ae47e994fec6fc5bb. GitHub pull_request inventory: 18 completed workflows; 17 success, 1 skipped (StudyHub Library Flow path condition), 0 failures, 0 in progress. Release Browser/Cross-System Regression https://github.com/apexstudying-cmd/prepza/actions/runs/50294641606 PASS; Backend Shared Extension Contract https://github.com/apexstudying-cmd/prepza/actions/runs/50294641592 PASS; Frontend Build (TypeScript, source-transform/module contracts, production Vite build and audits) https://github.com/apexstudying-cmd/prepza/actions/runs/50294641678 PASS; PostgreSQL Backup Restore Rehearsal https://github.com/apexstudying-cmd/prepza/actions/runs/50294641764 PASS (existing-database upgrade/data preservation and PostgreSQL 17 custom-format backup/restore). Admin Route, Academic Catalog, Student/Frontend contracts, E2EE Chat/Security, B2B, AI generation/economics, Study Hub Runtime, Study navigation, Kokoro worker and Prepza control API also succeeded. StudyHub Library Flow https://github.com/apexstudying-cmd/prepza/actions/runs/50294641598 was SKIPPED, not PASS. This is GitHub Actions evidence for this exact PR head; no local tests were run in this documentation reconciliation. PR #79 remains the sole open PR, draft and unmerged, targeting main at 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3.

The live source inspection confirms route_registry.py has register_chat_read_routes but no base-chat message-request registrar. Existing tests/test_backend_route_registry_contract.py verifies read-route forwarding and other feature registrars; it does not yet prove forwarding/order for GET /message-requests, accept and decline. Existing disposable-PostgreSQL tests characterize recipient-only decline, CSRF rejection, unauthorized participants, deletion and replay. Do not add a fake registrar just to satisfy a test: first define a narrow registrar for the request-list/accept/decline handlers with explicit dependencies and preserve its original registration point in app.py, then test dependency identity and URL-map registration/order against the real Flask app. Keep POST /chats, message sending, E2EE, attachments and realtime separate until their own lifecycle contracts pass.

No application code was changed in this run. Architecture remains IN_PROGRESS; release remains BLOCKED by missing ambassador-transfer implementations/state semantics, provider staging, retrieval/index invalidation and citation review, external monitoring/request-ID propagation, independent B2B viewability, human Shop/Home/PWA sign-off, performance and deployment readiness.



## 2026-12-20 — message-request extraction and exact-head workflow interruption

Live GitHub state: PR #79 remains the only open PR, draft and unmerged, targeting main at 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3. Current head is 7b05fda056db531141fe6bf971b244952a3d2380. The latest code/test ancestor is 91f819af78b6f876680dbb4ca62a09c4ef7e60f3; the current head commit is documentation-only and records the extraction verification limitation.

Source inspection confirms the narrow extraction is present: message_request_routes.py owns only GET /message-requests, POST /chats/<id>/accept-request and POST /chats/<id>/decline-request. route_registry.py forwards db, Conversation, ConversationParticipant, User, Message, require_csrf, display_name, active_participant and datetime. app.py registers it at the former location before GET /chats. Chat creation, message writes, E2EE, attachments and realtime remain outside. The route-registry contract test verifies dependency identity, methods, paths, endpoints and ordering; the existing disposable-PostgreSQL suite covers request authorization/CSRF/decline lifecycle.

Exact pull_request workflow inventory for 7b05fda: 18 completed workflow records; 17 concluded failure and StudyHub Library Flow was skipped by its path condition. Inspection of Backend Shared Extension, Frontend Build, Release Browser and PostgreSQL Backup Restore job records returned no step list/log URL (steps=null); therefore the failures occurred before accessible test-step evidence. Do not interpret them as 17 code-test failures, but equally do not claim the extraction passed. Exact-head code/test verification is NOT_TESTED; workflow execution is FAILED/UNDIAGNOSED. The previous 8cc36e6 head had 17 successful workflows and one path-conditioned skip, but it predates this extraction and cannot verify it.

No local suite was run because no connected working-tree/runtime is available in this run. Do not merge. Next: restore actionable CI execution or run the focused backend/real-PostgreSQL tests in a working checkout, then rerun full exact-head CI. Architecture remains IN_PROGRESS; release remains BLOCKED. No production/provider/payment/deployment operation occurred.


## 2026-12-22 — current PR-head verification update

2026-12-22: Current PR #79 head d7cece8689e21347d2cc64bd263f9484cbd0dd03 is six documentation-only commits beyond 7b05fda056db531141fe6bf971b244952a3d2380; compare confirms only qa/release_status.json and four documentation files changed. PR #79 is the sole open PR, draft/unmerged, targeting main 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3. Exact pull_request inventory on d7cece: 18 workflows, 17 workflow-level failures, one path-conditioned StudyHub Library Flow skip. GitHub accepted rerun requests for all 17 failed workflow runs; rechecks showed retries also completed as failures. Representative latest-attempt jobs (Frontend Build, Backend Shared Extension, Release Browser, and both PostgreSQL restore jobs) returned no steps/log URL; job-log retrieval returned BlobNotFound/404. This is an Actions execution/diagnostic failure, not evidence that 17 application test suites ran and failed. Test-step results and root cause remain NOT_TESTED/UNDIAGNOSED. Do not claim the message-request extraction passes or merge. Source inspection confirms message_request_routes.py owns GET /message-requests and POST accept/decline, with explicit nine-dependency registration in route_registry.py and registry tests importing the registrar. Chat creation, message writes, E2EE, attachments and realtime remain outside. No local checkout/runtime is available, so no local tests were run. Architecture IN_PROGRESS; release BLOCKED. No provider, production-data, payment, paid-infrastructure, merge or deployment action occurred.
