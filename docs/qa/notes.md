## 2026-12-29 — confirmed local database ownership and AWS launch context

The product owner confirms that the PostgreSQL database containing Prepza's student history is currently running on their own computer. Treat that local database as the current data source to preserve for hosting; do not assume the old Render URL is the active database or current deployment. The product owner explicitly says the Render URL previously recorded in project context belongs to an older deployment.

The repository's earlier migration record remains relevant but is not proof of the current machine's live database state: it records a local pre-change dump (`prepza-local-before-reset.dump`, approximately 471 KB), a separate historical Supabase source export, and an incomplete data-import/login verification at the 2026-10-31 checkpoint. Before migration, verify the current local PostgreSQL instance, exact database name, current Alembic revision, active row counts and the existence/freshness of a new backup. Do not assume the historical dump is current or complete.

The product owner reports that USD 100 in AWS credits remain in the account. This is user-confirmed, not independently verified through the AWS credits API. The deployment plan must stay within available credits, use cost alerts/budgets where possible, and must not create paid resources or incur charges beyond credits without explicit approval.

Safety and execution rules:
- No database restore, Alembic upgrade, endpoint switch, deletion, or production-data mutation until a fresh backup is verified and a disposable restore/migration rehearsal preserves student records.
- The existing `docker-compose.vps.yml` PostgreSQL service creates a separate database volume and overrides `DATABASE_URL`; do not start it as the production database by default.
- Keep credentials, connection strings, personal student records and dump files out of GitHub. Record only non-sensitive operational facts and evidence here.
- Before asking the product owner for another deployment detail, inspect this repository's deployment, migration, QA and learning notes first. Ask only for information that is not recorded or cannot be verified safely.
- No AWS application resource has been provisioned and no data has been moved as part of this documentation update.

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

# Prepza Learning Notes

This file is the running learning record for building Prepza.

The goal is not only to record what changed, but also what I learned, why we made the design decision, what evidence proved it, and how I would explain the decision in a technical interview.

These notes should grow alongside the production-readiness audit so someone can later trace the learning curve from a working laptop setup to a deployable production system.

## 2026-10-31 — My Study screen extraction and build-transformer reconciliation

The remaining My Study extraction was consolidated in [PR #61](https://github.com/apexstudying-cmd/prepza/pull/61), based on `main` commit `fced492950e6f038f4b070e3e0dd452dd474ce0d`. The tested PR head is `48cae15227e7af3fe30c6b3fc62e2a7995a59cc7`; the final documentation-only PR head `423cabde07954fc7f5fa8224087cd8b6b3f0bfa6` was squash-merged to `main` as `11e626f943f05e48161e8a8b4487715ac9257f53`.

### What changed

- Moved the existing My Study screen into `frontend/src/screens/study/StudyMaterialsScreen.tsx`, removing 185 source lines from `App.tsx` (14,758 → 14,573).
- Kept the existing `/me`, `/documents`, and `/library/saved` request contracts, offline IndexedDB account scoping, parallel online/offline material merge, saved Library list, generated-material replay, and existing navigation targets.
- Passed the existing app-shell loading, error, and empty-state components into the module through typed props. The screen does not import `App.tsx`.
- Preserved last-study resume by passing `rememberLastStudyDocument` into the extracted screen through an optional callback wired by the prebuild transform.
- Updated `tools/apply_library_my_study_separation.py` to recognise the extracted module, remove the duplicate Saved tab from Library, retain saved items in My Study, and remain idempotent on the next prebuild.
- Updated `tools/apply_last_study_resume.py` to patch the extracted module/route callback rather than relying on the inline function. The legacy navigation transform now avoids re-inserting the inline screen.
- Updated the AI-generation contract to read the screen from its feature module and added tests for module ownership, saved Library integration, online/offline/replay contracts, and both transformers' idempotency.

### What the failed CI runs taught us

The first integration run exposed two real issues before merge: the Library/My Study transformer had been relying on the inline screen's `savedLibrary` variable as its completion marker, and the extraction patch initially used source offsets after inserting an import. The first caused a stale Library transform to run against already-evolved `toggleSave` code; the second cut into the preceding `TopBar` component. Both were corrected, and the exact final tested head passed TypeScript, production build, source-transform tests, and the full browser regression. These failed intermediate runs remain useful evidence and are not represented as passing runs.

### Verification evidence

[Release Browser and Cross-System Regression run 41231276667](https://github.com/apexstudying-cmd/prepza/actions/runs/41231276667), tested head `48cae15227e7af3fe30c6b3fc62e2a7995a59cc7`, passed:

- Production Docker image build; disposable PostgreSQL and Redis; 43 migration files and controlled SQL migration ledger.
- Full disposable PostgreSQL suite: **98 passed, 0 failed, 3,536 warnings**.
- Mobile/tablet responsive browser smoke and B2B browser-to-ledger metering regression.
- My Study local-first PDF opening, with zero source-document detail/reading GETs; offline Study Hub lifecycle and reload/resume.
- All 12 canonical generated-material GET/replay paths across three fixture documents; all private/cacheable; zero generation POSTs during offline replay.
- Cached podcast descriptor and audio Blob reopened offline; responsive screenshots uploaded.

The [Frontend Build run 41231276655](https://github.com/apexstudying-cmd/prepza/actions/runs/41231276655), [Student Frontend Contract run 41231276740](https://github.com/apexstudying-cmd/prepza/actions/runs/41231276740), and student/admin/B2B, AI generation/economics, E2EE, navigation and control-API workflows also passed on the same head. The separate StudyHub Library Flow workflow was skipped; its offline and replay behavior was exercised by the release-browser workflow.

### What remains

- `App.tsx` is still 14,573 lines and `app.py` remains approximately 10,332 lines. This extraction is a boundary improvement, not completion of repository modularization.
- Continue with low-risk frontend slices and audit each source transformer before moving another screen.
- Design the backend app-factory, extension, model-import and blueprint boundaries before moving any ORM models or routes.
- Keep provider checks separate; this CI run does not prove live Paystack, SES, OpenAI, R2 or GPU behavior.

## 2026-10-31 — Behaviour-preserving repository architecture refactor

The architecture plan and current module map live in [Repository Architecture and Safe Refactor Plan](../architecture/REPOSITORY_REFACTOR_PLAN.md).

### What was changed

- Created a dedicated API client module at `frontend/src/lib/appApi.ts`, preserving the original cookie credentials, JSON request headers, and `ApiError` behavior.
- Moved the existing shared brand palette and light/dark theme store to `frontend/src/theme/theme.ts`.
- Moved the shared icon map to `frontend/src/ui/icons.tsx`.
- Moved the shared university/program option types to `frontend/src/types/academic.ts`.
- Moved the existing academic profile-completion screen to `frontend/src/screens/onboarding/CompleteProfileScreen.tsx`.
- Moved the existing ambassador application/dashboard/referrals/payout-request screen to `frontend/src/screens/ambassador/AmbassadorScreen.tsx`, keeping its API paths and profile-navigation callback intact.
- Moved the settings screen to `frontend/src/screens/settings/SettingsScreen.tsx`, preserving account, email/password, privacy, notification, theme, logout and account-deletion flows.
- Extracted the shared `Pill` component to `frontend/src/ui/Pill.tsx` and browser push subscribe/unsubscribe logic to `frontend/src/lib/pushNotifications.ts`.
- Kept `App.tsx` as the integration point and navigation composition root. It has now fallen from 16,032 to 14,945 lines with 142 top-level function/arrow declarations. This is still an incremental extraction, not a complete frontend rewrite.
- Added a repository architecture plan, frontend module ownership guidance, and a README module map.

### What the build investigation taught us

Prepza's frontend `prebuild` command runs a chain of Python source transformers before TypeScript and Vite. Several older transformers assumed the shared API helper was still declared in `App.tsx`. Moving it exposed those assumptions in CI. We updated the offline-data, sync-queue, queue-hardening, StudyHub offline-save, document-progress, and screen-loading transforms to target the new API module. We also corrected the Shop import transform to use the current App import structure.

This matters because a source transform can compile and still remove or misplace a component. The earlier `ExploreScreen` runtime bug was caused by a section replacement that removed the wrapper while leaving its route reference. A regression contract now protects that wrapper after the generation UI transform.

### Settings extraction — test-first evidence

The Settings extraction was done as a separate slice:

1. Added module-boundary and behavior-contract tests first. The first CI run failed because the feature module and imports did not exist yet (**3 expected failures, 9 existing tests passed**).
2. Moved the existing Settings screen without redesigning its state or API behavior; moved the shared `Pill` component and push subscribe/unsubscribe helpers into focused modules.
3. The first TypeScript run exposed a missing shared-icon import. Added an explicit regression assertion and the import.
4. The corrected frontend build run passed **12 source-transform/module-contract tests**, **5 offline Library regression tests**, TypeScript, service-worker validation, Vite production build, and screen-loading/offline/calling architecture audits.

The Settings module keeps its existing `/me`, `/profile`, `/change-email`, `/change-password`, `/delete-account`, `/logout`, notification-preference, opportunity-discovery, and push-subscription request contracts. The navigation callback is narrowed to the three routes this screen actually invokes; runtime destinations are unchanged.

### Verification evidence

[Release Browser and Cross-System Regression run 41222704363](https://github.com/apexstudying-cmd/prepza/actions/runs/41222704363), tested code commit `ba93150bf9df4348aada6d680bf4bfc4ddc595bb`, passed:

- Frontend TypeScript check and production Vite build.
- Disposable PostgreSQL and Redis setup, Alembic migrations, and controlled SQL migration ledger.
- Full disposable PostgreSQL suite: **98 passed, 0 failed**.
- Mobile/tablet responsive browser checks.
- B2B browser-to-ledger metering regression.
- Online/offline Study Hub lifecycle and generated-artifact replay journeys.
- Responsive screenshot upload.

The offline browser journey verified that saved Study Hub documents survive offline reload, existing Summary/Flashcards/Practice Questions/Mind Maps reopen without generation POST requests, and cached podcast audio remains available offline.

### What remains

- Extract additional frontend screens only after mapping and updating the prebuild scripts that currently rewrite `App.tsx`.
- Split the very large `AdminSection`, chat, group, document-study and navigation surfaces into domain-owned modules with explicit props and contract tests; Settings is now extracted.
- Design the backend `app.py` split around shared extensions, ORM model ownership, and route blueprints; do not move models/routes mechanically.
- Keep provider checks separate: this CI run does not prove live Paystack, SES, OpenAI, R2 or GPU behavior.

## 2026-10-31 — Podcast Library screen extraction

The follow-up work was tracked in [PR #59](https://github.com/apexstudying-cmd/prepza/pull/59), branch `refactor/podcast-library-screen`, and merged to `main` as `6a780eaf58976e2ff851615ec266c8aed75e2071`.

### Why this was the next slice

The Podcast Library was a relatively contained screen: it loads the user's podcast list, renders the same loading/empty/error states, displays episode metadata, and navigates to the existing player. Its list cache and metadata helpers were previously mixed into `App.tsx`. The screen does not own generation or audio playback; those remain in their existing modules.

### What changed

- Moved `PodcastLibraryScreen` to `frontend/src/screens/podcast/PodcastLibraryScreen.tsx`.
- Moved the shared `PodcastItem` type, podcast colour helper and duration formatter to `frontend/src/types/podcast.ts`; Home and the Library now share that contract.
- Kept the session-level podcast-list cache beside the screen that owns it.
- Kept the exact `GET /podcasts` request, player navigation, Home back navigation, duration formatting, loading delay/skeleton, and empty/error presentation.
- Passed the existing app-shell skeleton/feedback components through typed props. The feature module does not import `App.tsx`, duplicate generic components, or introduce a circular dependency.
- Removed 58 lines from `App.tsx` (14,945 → 14,887); the file remains large and needs further staged extraction.

### Test-first and build evidence

1. Added three module-boundary/behavior-contract tests before the implementation and committed a temporary module placeholder.
2. The first focused CI run failed as expected: all three new contracts reported the missing import/module/helper.
3. Implemented the module and integration wiring.
4. The corrected frontend build workflow passed **15 source-transform/module-contract tests**, **5 offline Library regression tests**, TypeScript, service-worker validation, the production Vite build, and the screen-loading/offline/calling architecture audits.

The full release browser workflow passed against the exact application-code commit `c24251a96ac20f9cb1cf4b6f4b7e36afdb3b051d` in [run 41226775690](https://github.com/apexstudying-cmd/prepza/actions/runs/41226775690): production image build, disposable PostgreSQL/Redis, Alembic and SQL migration-ledger checks, responsive browser checks, B2B browser-to-ledger regression, **98 passed / 0 failed** in the full disposable PostgreSQL suite, and online/offline Study Hub plus generated-artifact journeys all passed. The browser run also verified cached podcast audio and that offline artifact replay made no generation POSTs. The focused frontend build [run 41226775687](https://github.com/apexstudying-cmd/prepza/actions/runs/41226775687) passed 15 source-transform/module-contract tests, 5 offline Library regression tests, TypeScript, service-worker validation, Vite build, and architecture audits. Documentation-only commits after the tested application-code SHA do not change runtime source. Live external provider behavior remains outside these tests.

## 2026-10-31 — Local Supabase data migration and deployment architecture

The full, step-by-step record lives in [Local Supabase Data Migration Walkthrough](../engineering/LOCAL_SUPABASE_DATA_MIGRATION_WALKTHROUGH.md). This section is a short learning index; the walkthrough is the source of truth for commands, detailed outputs, and the import checklist.

### What I learned and verified

- PostgreSQL custom-format dumps (`pg_dump -Fc`) can be inspected and selectively restored with `pg_restore`. A successful `pg_restore --list` verifies archive readability, not destination compatibility.
- We exported Supabase through its Session Pooler after the direct database hostname did not resolve from Docker. The export was read-only and used TLS; credentials were passed through environment variables and are not recorded here.
- We backed up the existing local database before attempting any import. The source archive is separate from the destination recovery backup.
- Alembic is schema version control for SQLAlchemy/PostgreSQL. Alembic's revision ID is declared inside a migration file; it does not have to match the filename.
- The local database revision (`20261007_doc_material`) is a valid revision declared in `20261007_document_content_material_link.py`. The rebuilt app image contains later migrations through `20261030_shared_study_streak`.
- Building a Docker image does not automatically apply Alembic migrations. In this Compose setup the app starts Gunicorn; no automatic migration command was found in the Dockerfile/Compose app startup configuration.
- GitHub stores repository history and documentation. Hosting runs deployed artifacts. Docker's build context and `.dockerignore` determine which repository files are sent to the builder; the current `COPY . .` means docs are copied into the runtime image unless excluded.

### Current state — do not overstate completion

- Supabase source archive created and readable; local backup created.
- Initial public table inventory: local 112, Supabase 107. Five table names are local-only; no source-only names were found in this first comparison.
- The inventory does not prove matching columns, constraints, indexes, defaults, or sequences are compatible.
- Data import and local login are **not yet performed or verified**.
- Supabase remains a read-only source. No full-archive restore or live schema change is permitted for this task.

### Next learning steps

1. Compare actual table definitions and sequence behavior, not only table names or raw SQL text.
2. Review all pending Alembic operations and rehearse them on a disposable database.
3. Plan a data-only allowlisted import, including foreign-key order and sequence repair.
4. Verify the existing account can log in locally and test representative screens.
5. Record the actual results in the walkthrough and QA evidence.

## 2026-10-04 — Starting the learning record

### 1. Docker: the basic idea

**What I learned**

Docker lets us run Prepza inside a controlled environment called a container. Instead of depending on exactly what is installed on my Windows laptop, the application and its runtime dependencies can be assembled into a repeatable environment.

For Prepza, Docker is especially useful because the real application is not just one Python file. It depends on Python packages, PostgreSQL, Redis, the Flask application, realtime services, and background workers.

Docker Compose lets us describe those pieces as services and start them together.

**How Docker helped me**

My laptop is Windows, while our production-style Linux containers run a Linux environment. Docker gives Prepza a consistent Linux-based runtime without me having to turn my whole laptop into a Linux computer.

Our local QA environment therefore gets much closer to the environment Prepza will actually run in.

### 2. The laptop 'superpower': virtualization

**What I learned**

Docker containers are lightweight, but on Windows they still need a Linux environment underneath them for Linux containers.

I enabled the hardware/software virtualization support needed by Docker Desktop. In simple terms, this lets my computer create and run virtualized environments efficiently.

This is different from saying that Docker creates a full virtual machine for every container. Containers share the underlying Linux kernel provided by Docker's Linux environment, which makes them much lighter than running a separate full operating system for every application component.

**Why this matters**

This is one of the reasons Docker Desktop can run Linux-based Prepza services on my Windows laptop.

### 3. Docker Compose: running Prepza as a small system

Instead of manually starting PostgreSQL, Redis, Flask, and the other pieces one by one, our Compose file describes the services and their relationships.

For the VPS-style setup we currently use:

- postgres = the database
- redis = realtime/event infrastructure
- app = the main web application
- realtime = the realtime Socket.IO service
- chat-worker = background worker that consumes chat events

A useful mental model is: Compose = the conductor; containers = the musicians.

The services need to work together, so Compose also handles their networking, startup dependencies, and environment configuration.

### 4. Why we rebuild before QA

Our standard local QA loop deliberately does this:

    git fetch origin
    git reset --hard origin/main
    docker compose -f docker-compose.vps.yml build app
    docker compose -f docker-compose.vps.yml up -d app
    docker compose -f docker-compose.vps.yml exec app python -m pip install -r requirements-test.txt
    docker compose -f docker-compose.vps.yml exec app python tools/run_local_qa.py

**Why**

The Docker image is a packaged snapshot of the application at build time. If code changes but the image is not rebuilt, I can accidentally test an older version.

So rebuilding is part of making the test result trustworthy.

### 5. A real production lesson from today's realtime QA

We fixed a test-fixture registration problem, but the next run revealed something more valuable: the test suite reached the real application and database and found actual integration defects.

The current run was: **69 passed, 5 failed, 3362 warnings.**

The failures are not five unrelated failures. Two important root causes appeared:

#### Root cause A — Flask application setup happens too late

The realtime tests import realtime_server after the Flask application has already handled a request.

realtime_server.py then tries to register routes through register_offline_activity_routes(app, db). Flask correctly rejects this because application route setup is supposed to happen before the app starts handling requests.

**Lesson:** application initialization order matters. A module that registers routes is part of application startup, not something we should lazily perform after requests have begun.

#### Root cause B — ORM model and database schema disagree

The SQLAlchemy model for message_attachment expects source_document_content_id, but the QA PostgreSQL database does not contain that column.

The database therefore raised psycopg2.errors.UndefinedColumn.

This is a classic **schema drift / migration reconciliation** problem: the Python code knows about a column that the database schema has not received.

The following retry/offline tests then inherited the aborted database transaction, which is why they produced InFailedSqlTransaction errors instead of exposing completely independent root causes.

**Lesson:** when debugging integration tests, look for the first database/application error before treating every later failure as a separate bug.

### 6. Why these failures are actually useful

A test that says 'the function exists' is weaker than a test that starts the application, talks to PostgreSQL, performs an authenticated operation, and discovers that the actual database schema is wrong.

This is why we are doing the production-readiness audit gate by gate.

We want evidence of:

frontend → HTTP/API → Flask → service logic → database/storage → realtime/worker infrastructure

rather than only evidence that individual files look correct.

## Interview-ready explanations

### Docker

> I used Docker to make Prepza's runtime reproducible. Instead of relying on my Windows host environment, I run the application and its infrastructure dependencies in defined Linux containers, with Docker Compose coordinating the services.

### Virtualization

> On Windows, I enabled the virtualization support Docker Desktop needs to run Linux-based containers efficiently. I learned that containers are not simply full VMs; they use a Linux environment and share its kernel, which keeps them lighter.

### Docker Compose

> I used Docker Compose to model Prepza as multiple cooperating services—PostgreSQL, Redis, the web app, realtime service, and a chat worker—so I can reproduce their networking and dependencies locally.

### Schema drift

> During integration testing, the SQLAlchemy model expected a column that the PostgreSQL schema did not have. That exposed schema drift. Rather than patching the test around it, I treat the migration history and ORM model as a contract that must reconcile before deployment.

### Integration testing

> I don't consider a feature production-ready just because unit or static tests pass. I want to exercise the real request path and infrastructure, because integration testing can reveal failures at the boundaries between the application, database, workers, and realtime system.

## Learning curve

### Stage 1 — Local environment
- Learned Git basics needed to synchronize the local working tree with main.
- Installed the local development tools needed by Prepza.
- Learned why Docker Desktop needs virtualization support on Windows.
- Learned the difference between a container and a full virtual machine.
- Learned how Docker Compose starts a multi-service application.

### Stage 2 — Production-readiness engineering
- Learned to use a disposable PostgreSQL QA database.
- Learned that Alembic migrations must bring the database to the expected schema.
- Learned to distinguish a root-cause failure from cascading transaction failures.
- Learned why realtime infrastructure needs explicit integration tests.
- Learned that an application's initialization order is part of runtime correctness.
- Learned that passing static tests is not enough to prove a production system works.

### Next things to learn
- How to reconcile the missing message_attachment.source_document_content_id migration.
- How Flask application initialization should be structured so routes are registered exactly once and before requests.
- How Socket.IO authentication and conversation membership work end-to-end.
- How E2EE messages move from the client to persistence and realtime delivery without storing plaintext.
- How Redis Streams and the chat-worker provide durable realtime event processing.
- How deployment rehearsal proves the production configuration matches what we tested locally.

## Rule for future notes

For every important change or discovery, add:
1. What happened
2. Why it mattered
3. What we changed
4. What evidence proved it
5. What I learned
6. How I would explain it in an interview

The notes are part of the project, not an afterthought.

## 2026-10-05 — Realtime/schema reconciliation in progress

### What we changed today

1. **Moved realtime route registration into application startup.**
   - `offline_activity_routes.py` and `e2ee_production_hardening.py` were being registered from `realtime_server.py`.
   - That was unsafe because `realtime_server.py` can be imported after Flask has already served a request.
   - Route registration now happens at the end of `app.py`, after the application's models and base routes exist.
   - `realtime_server.py` is now an entrypoint for Socket.IO behavior rather than a late route-registration mechanism.

2. **Added an Alembic schema reconciliation for chat attachments.**
   - The ORM already had `MessageAttachment.source_document_content_id`.
   - The verified SQL migration `migrations/20260926_chat_study_document_share.sql` also existed, but the disposable QA harness runs the Alembic chain and does not automatically execute the hand-managed SQL migration directory.
   - We added `alembic/versions/20261005_chat_attachment_source_document.py` so the Alembic-managed QA database receives the same column, foreign key, and index.
   - The migration is idempotent for the column, constraint, and index so fresh and existing databases can converge safely.

### Important lesson

**`alembic upgrade head: OK` does not automatically mean the runtime schema is correct.**

It only proves the migrations that Alembic knows about completed successfully. If an older migration system, manual SQL migration, baseline snapshot, or ORM change is outside that chain, the database can still disagree with the application.

For Prepza, we are therefore reconciling:
**ORM model ↔ baseline schema ↔ migration history ↔ actual disposable PostgreSQL database.**

### Current evidence

The previous QA run reached the real PostgreSQL-backed realtime tests and reported:
**69 passed, 5 failed, 3362 warnings.**

The two confirmed root causes were the late Flask route registration and the missing `message_attachment.source_document_content_id` column. The remaining transaction-aborted failures must be rerun after those root causes are fixed before being classified independently.

The fixes are committed directly on `main`. They are **not yet considered proven** until the standard Docker rebuild + test-dependency install + full QA loop passes.

### Interview-ready explanation

> I found a schema-drift problem during integration testing. The ORM and an existing SQL migration knew about a column, but the Alembic-managed disposable database did not. I traced the discrepancy across the baseline schema and migration systems and added an explicit Alembic reconciliation instead of modifying the QA database manually.

A second interview point:

> I also learned that Flask application initialization is part of correctness. Route registration belongs in application construction, before requests are handled, rather than in a secondary realtime entrypoint that may be imported later.

### Next verification

- Rebuild the application image.
- Reinstall the test requirements as part of the standard QA loop.
- Run the full real-world QA suite again.
- If the five realtime failures disappear, separately verify the Redis-backed production realtime path before marking the realtime gate green.


## 2026-10-05 — Latest QA result and chat scaling lesson

### Latest standard QA evidence

The standard Docker QA loop was rerun from origin/main at commit 1297c66. The migration revision-ID problem is fixed: Alembic now reaches "Alembic upgrade head: OK". The full suite reached 70 passed, 4 failed, 3377 warnings in 41.92s.

Realtime/E2EE is therefore NOT GREEN yet.

The four failures currently reduce to three important areas:

1. Duplicate Flask routes: GET /study-time/offline-baselines and POST /study-time/offline-sync are each registered by two endpoint functions. This teaches that the final Flask url_map must be checked, not just individual route definitions.
2. Late Flask after_request setup: realtime_server.py still registers an after_request hook when imported after the app has already handled a request. Routes were moved into startup, but this hook is another form of late application setup. The correct lifecycle is: create/configure app -> register routes/hooks/extensions -> serve requests.
3. Plaintext E2EE enforcement: the direct E2EE endpoint accepted {"body": "THIS IS PLAINTEXT"} with HTTP 201 when the contract expects HTTP 409 before persistence. We must trace authentication -> membership -> E2EE validation -> persistence and find the bypass.

The two socket failures are symptoms of the same late after_request problem, so they should not be counted as two unrelated root causes.

### Alembic revision-ID lesson

The earlier migration failure happened because the revision ID was longer than the 32-character storage available to Alembic's version table. We shortened 20261005_chat_attachment_source_document to 20261005_chat_attach_source_doc. The new run reaching Alembic upgrade head: OK proves that specific migration bookkeeping failure is resolved.

### Future chat scaling design — not implemented yet

We should not delete the server copy of a chat message immediately after delivery. Delivery means a device received an event; it does not prove that the message is durably recoverable. A browser can crash, IndexedDB can be cleared or evicted, a device can be lost, or the user can sign in on another device.

The safer mental model is:

message -> PostgreSQL encrypted history + recipient device IndexedDB

PostgreSQL remains the durable source of truth. IndexedDB is the local cache/offline layer. A future encrypted backup should be created on the device and encrypted before leaving it; email can be a destination for ciphertext, not the chat database.

### Message partitioning, explained simply

Partitioning means splitting one very large logical message dataset into smaller physical sections so the database can manage it more efficiently. Think of one giant library being divided into labelled rooms. The application can still treat it as one logical collection.

A future time-based example could look like:

messages_2026_10
messages_2026_11
messages_2026_12
messages_2027_01

We should NOT choose the partition key just because it sounds scalable. First measure:

- messages created per day/month;
- average and percentile message/ciphertext size;
- total table and index storage growth;
- which history ranges users actually read;
- query latency as the dataset grows;
- which conversations are hot versus rarely accessed;
- backup and restore time.

Those measurements tell us whether partitioning is useful and what key makes sense. For example, if most reads are for recent messages, time-based partitions may fit well. If users constantly read very old conversations, aggressive time-based strategies may be less helpful.

### Archival, explained simply

Archival means moving old, rarely accessed data out of the hottest storage path while keeping it recoverable. Think of moving old books from the library's main room into a labelled storage room.

A future flow could be:

active PostgreSQL data -> measured age/access threshold -> colder/cheaper archive storage -> optional deletion after an explicit retention policy

Again, the threshold should be measured, not guessed. We should observe storage growth, access frequency, query latency, and backup costs before deciding something like "archive after 90 days."

### Partitioning versus archival

Partitioning mainly organizes a large database dataset into smaller pieces. Archival mainly moves cold data to a cheaper storage tier. They can be combined. Deletion is different: it permanently removes data under a defined policy.

### Why IndexedDB cannot be the only permanent chat store

Browser storage is useful for recent history and offline queues, but users can clear site data and browsers can impose storage limits. A good future design is to keep recent/frequently used history locally, keep unsent messages locally until the server confirms persistence, and fetch older history from the durable server store when needed.

### E2EE backup lesson

Do not email raw chat history. For an E2EE backup, encrypt the backup on the user's device before it is uploaded, emailed, or stored elsewhere. The backup destination should receive ciphertext. Key recovery must also be designed explicitly: if the only decryption key is lost with a device, the backup may be useless.

### Engineering principle learned

Scale architecture should be driven by measured workload, not fear of future scale. The sequence is: prove the current system -> launch/test -> measure volume, access patterns, storage and latency -> identify the real bottleneck -> choose partitioning, archival, object storage or retention policy -> load-test -> migrate carefully.

### Interview-ready explanations

**Why keep a server copy?** Delivery acknowledgement proves receipt of an event, not durable recoverability. I would keep encrypted server history as the durable source of truth and use IndexedDB as a local cache/offline layer.

**Partitioning:** I would partition a large message dataset only after measuring write volume, read patterns, index size, storage growth and query performance, then choose a partition key that matches the workload.

**Archival:** I would move cold, rarely accessed history to cheaper storage based on measured access and storage patterns while preserving a recovery path.

**E2EE backup:** I would encrypt the backup on the client before it leaves the device, so email or cloud storage only sees ciphertext, and I would design key recovery explicitly.

**Overall:** I do not optimize for hypothetical scale. I instrument the system, measure the workload, identify the bottleneck, and then choose the appropriate scaling technique.

### Historical audit snapshot

At the time these notes were written, the realtime/E2EE gate still had four failures. That snapshot was subsequently resolved and must not be read as the current release status. The later 74/74 QA record is authoritative for the current full-suite result.

## Latest Realtime/E2EE fixes — 2026-10-05

### What the 70-pass / 4-fail QA run taught us
The four failures reduced to three root causes: duplicate offline study routes, Flask realtime hooks being registered from `realtime_server.py` after the app had already served a request, and the direct E2EE message endpoint accepting a plaintext body without a nonce.

### What we fixed
- Removed the older duplicate `/study-time/offline-baselines` and `/study-time/offline-sync` implementations from `app.py`; the startup-registered `offline_activity_routes.py` implementation is now canonical.
- Removed the three Flask `after_request` realtime hooks from `realtime_server.py`. They were lifecycle-unsafe because importing the realtime entrypoint could happen after Flask had already handled a request.
- Added `chat_realtime_dispatch.py` so message delivery is explicitly dispatched **after the database commit**. Redis-backed deployments enqueue to the durable chat stream; local/single-instance mode lazily uses Socket.IO direct delivery. Dispatch failures are logged without pretending database persistence failed.
- Strengthened the message and edit contract so both `direct_v1` and `group_v1` E2EE messages require a nonce whenever a body is supplied. Plaintext is rejected with HTTP 409 before persistence.
- Moved chat timestamp normalization into `_serialize_chat_message()` instead of another late Flask response hook.

### Why this design is better
The important lifecycle rule is: **construct the Flask application and register all routes/hooks during startup; do not mutate application setup after the first request.** Realtime delivery is a post-commit side effect, not a Flask response-hook dependency. PostgreSQL remains the durable source of truth; Redis/Socket.IO are delivery infrastructure.

### Evidence still required
The code fixes are on `main`, but Gate 4 is not GREEN until the standard local QA suite is rerun and passes, followed by the Redis-backed realtime smoke test and the calling runtime test.

### Interview-ready explanation
> “We found a lifecycle bug where realtime behavior depended on importing a module that registered Flask hooks after requests had already started. I moved delivery to an explicit post-commit dispatch path and kept PostgreSQL as the source of truth. We also found a security-contract gap where direct E2EE messages could carry plaintext; the endpoint now requires an encryption nonce for E2EE bodies and rejects invalid writes before persistence.”



## 2026-10-05 — Realtime/E2EE gate: full QA now GREEN

### Latest evidence

The standard Docker QA loop was rerun from `origin/main` at commit `fb44ed4`:

- Docker image build: **successful**
- PostgreSQL and Redis: **healthy**
- Test dependencies: **installed**
- Alembic upgrade head: **OK**
- Full real-world QA suite: **74 passed, 0 failed, 3375 warnings**
- QA database: retained for inspection

The previous five realtime failures are therefore resolved at the full integration-test level.

### What this proves

This is stronger evidence than the earlier static checks because the suite exercised the application against the real PostgreSQL-backed local environment and reached the realtime/E2EE integration boundaries.

The warning count does **not** represent failed tests. The warnings are mainly technical-debt items such as deprecated `datetime.utcnow()` usage and a legacy SQLAlchemy `Query.get()` call. They should be cleaned up later, but they do not currently block correctness.

### Important architecture lesson

Prepza has two different responsibilities in the realtime path:

**Durable truth**
- PostgreSQL stores the persisted message state.
- The HTTP message route commits the database transaction first.

**Delivery**
- Socket.IO provides low-latency delivery.
- Redis provides the cross-process/multi-instance message queue and chat event stream when configured.
- The dedicated chat worker consumes the Redis Stream and republishes through Socket.IO.

This distinction matters because receiving a realtime event is not the same thing as proving that the message is durably stored.

### Why we are doing two more explicit checks

The 74/74 suite is enough to move the integration suite from failing to passing, but local QA currently configures `REDIS_URL=memory://` for its realtime tests. That exercises the direct/single-instance Socket.IO path.

Before declaring the production-style realtime gate completely GREEN, we therefore need explicit evidence that:

1. the actual Redis-backed path connects and is enabled;
2. the dedicated chat worker can consume Redis events;
3. authenticated call signaling works through `scripts/test_calling_runtime.py`.

### Commands to run next

From `~/prepza` in Git Bash:

    docker compose -f docker-compose.vps.yml up -d

    docker compose -f docker-compose.vps.yml ps

    docker compose -f docker-compose.vps.yml exec app python -c "from realtime_server import REALTIME_REDIS_ENABLED, REALTIME_REDIS_URL, _realtime_redis; print('REALTIME_REDIS_ENABLED=', REALTIME_REDIS_ENABLED); print('REALTIME_REDIS_URL=', REALTIME_REDIS_URL); print('REDIS_PING=', _realtime_redis.ping() if _realtime_redis else None)"

    docker compose -f docker-compose.vps.yml exec app python scripts/test_realtime_runtime.py

    docker compose -f docker-compose.vps.yml exec app python scripts/test_calling_runtime.py

    docker compose -f docker-compose.vps.yml logs --tail=100 chat-worker

The first command proves the production-style Compose stack is running. The Redis Python check proves the application is actually configured to use the Compose Redis service rather than silently falling back.

The realtime script and calling script prove the authenticated Socket.IO/calling behavior. The worker logs let us verify that the dedicated Redis chat worker starts cleanly.

### Learning today

I learned an important distinction:

> A system can pass its integration tests while still needing a separate test of a production-only infrastructure path.

That is not a contradiction. It means we deliberately test both the common application behavior and the infrastructure mode that will exist in production.

I also learned to think of Redis as **delivery infrastructure**, not as the permanent database for chat messages.

### Interview-ready explanation

> “I separated persistence from delivery. PostgreSQL is the source of truth for chat state; Socket.IO handles low-latency delivery; Redis provides cross-process fan-out and the event stream; and a dedicated worker consumes queued events. I don't treat successful realtime delivery as proof of durable persistence, so I test those concerns separately.”

### Audit status after 74/74

- Economics / entitlement truth — GREEN
- Authentication / authorization — GREEN
- AI generation runtime + frontend contract — GREEN
- Realtime/E2EE integration suite — GREEN
- Realtime production-style Redis path — **verification pending**
- Calling runtime — **verification pending**
- Storage/data integrity — BLOCKED until the required realtime verification is complete


## 2026-10-05 — Calling runtime reconciliation

### What we discovered
The calling feature was supposed to exist end-to-end. The current frontend still contained the WebRTC call experience and call signaling client, and the repository still contained the calling runtime regression test and architecture audit. However, `realtime_server.py` on current `main` had lost the backend WebRTC signaling handlers and `_active_calls` state. This caused `scripts/test_calling_runtime.py` to fail during collection with `cannot import name '_active_calls'`.

This was a real implementation/source-of-truth drift issue, not a Docker or Python import problem. Historical repository tooling confirmed that `tools/apply_calling.py` is the intended backend/frontend wiring patch.

### What changed
Restored the authenticated calling signaling boundary directly on `main`:
- `_active_calls` state and lock
- authenticated caller/target validation
- exact two-member conversation membership check
- voice/video invite routing
- accept/reject/end lifecycle
- WebRTC offer/answer/ICE routing
- target-only delivery through Socket.IO

The media itself still stays peer-to-peer through WebRTC; the server carries signaling metadata only.

### Why this matters
A frontend can still contain a complete feature while the backend contract it depends on is missing. Static/frontend checks therefore cannot prove the feature works. The runtime calling test is valuable because it exercises the actual Socket.IO handlers and authorization boundary.

### Interview-ready explanation
> "During the production-readiness audit I found a source-of-truth drift bug: the frontend and regression tests still expected WebRTC calling, but the realtime server no longer registered the corresponding signaling handlers. Instead of weakening the test, I traced the repository history to the intended calling patch, restored the authenticated signaling boundary, and then verified it through runtime tests."

### Verification still required
Rebuild and force-recreate the realtime/app containers from current `main`, reinstall test requirements, then run both `scripts/test_calling_runtime.py` and `scripts/test_realtime_runtime.py`. Do not mark the realtime/calling gate green until those runtime results are pasted and passing.


## 2026-10-05 — QA documentation and Python one-liner lesson

### What we documented

Added **actualtest.md** as the exact human-readable map of the full local QA suite.

Current verified structure:
- 10 QA test files
- 71 `test_...` functions
- 74 collected pytest cases
- 7 controlled QA users: 6 students + 1 admin
- 2 disposable organisation tenants used by authorization tests
- latest full run: **74 passed, 0 failed, 3375 warnings**

actualtest.md lists every test function, what it verifies, the controlled user roles, the suite boundaries, and what the 74/74 result does and does not prove.

### New Python lesson

The command we first tried failed with a `SyntaxError` because `python -c` executes a single simple statement and does not accept a compound `with ...:` block after a semicolon.

The important idea is not a Docker problem. Flask-SQLAlchemy requires an **application context** before using `db.session`.

A compact valid pattern for this kind of diagnostic is:

    docker compose -f docker-compose.vps.yml exec app python -c "from app import app, db, User; ctx=app.app_context(); ctx.push(); users=[db.session.get(User,i) for i in (7,8,9)]; [print('user_id=',u.id,'session_version=',u.session_version,'suspended=',u.is_suspended) for u in users if u]; ctx.pop()"

### Why this matters

This taught me to distinguish:

- **Python syntax/context errors** — the diagnostic command itself is invalid or lacks the Flask application context;
- **database/application errors** — the command runs but the data or application behavior is wrong.

The failed command therefore gave us no evidence yet about users 7, 8, and 9. We need a valid application-context query before changing the realtime tests.

### Interview-ready explanation

> "When debugging Flask-SQLAlchemy from a container shell, I have to establish the Flask application context before accessing `db.session`. I also learned that Python's `-c` mode does not allow a compound `with` block after a semicolon, so for compact diagnostics I can explicitly push and pop an application context."

### Realtime test-user lesson

The focused runtime scripts use persistent local database identities differently from the disposable full QA world. The full QA suite creates deterministic users dynamically; the focused scripts currently use hard-coded runtime IDs. Because socket authentication compares the session's `_session_version` with the database's current `User.session_version`, hard-coded session versions can become stale. We must inspect the actual users before weakening or changing the authentication code.


## 2026-10-05 — Focused realtime/calling fixtures made self-contained

### What we discovered

The Docker application database reported:

    USER_COUNT= 0

The focused runtime scripts were still assuming persistent users with IDs 7, 8, and 9. That made their socket sessions fail authentication because the realtime server correctly checks that the session user exists, is not suspended, and has the matching current session version.

The full 74/74 QA suite was not affected because its disposable `prepza_qa` database creates its own controlled users.

### What changed

Added `scripts/runtime_test_fixtures.py`, which creates three isolated runtime users with unique `@test.invalid` emails at test start and removes them afterward.

Updated:
- `scripts/test_realtime_runtime.py`
- `scripts/test_calling_runtime.py`

Both now:
- use dynamically created database user IDs;
- use the users' real `session_version`;
- avoid assumptions about IDs 7/8/9;
- clean up their temporary users;
- continue exercising the real authenticated Socket.IO boundary;
- keep the membership/calling authorization checks mocked only where the test is specifically isolating realtime behavior.

The realtime message test was also reconciled with the current architecture: it now calls `dispatch_message()` rather than the removed `broadcast_message_response()` helper.

### Why this matters

A runtime test should own the test data it depends on. Database primary keys are implementation details, not stable identities.

This is also a security lesson: when a test failed because its users did not exist, the correct response was **not** to bypass authentication. The authentication failure was correct. We fixed the fixture instead.

### Interview-ready explanation

> "I found that a focused Socket.IO regression test depended on hard-coded database IDs and a hard-coded session version. In a fresh environment the database had zero users, so authentication correctly rejected the sockets. I made the runtime test self-contained by creating disposable users, reading their real IDs and session versions, and cleaning them up afterward. That keeps the test realistic without weakening the authentication boundary."

### Verification required next

Fetch current `main`, rebuild and force-recreate the app/realtime/chat-worker containers, reinstall test requirements, then run the focused realtime and calling tests.

The expected first verification mode is `REDIS_URL=memory://` because Flask-SocketIO's in-process test client cannot be initialized with the production Redis message queue configured. After the Socket.IO behavior passes, separately verify the production Redis path with the real `redis://redis:6379/0` configuration and the chat worker.

### Audit status

- Economics / entitlement truth — GREEN
- Authentication / authorization — GREEN
- AI generation runtime + frontend contract — GREEN
- Realtime/E2EE integration suite — GREEN
- Focused realtime Socket.IO runtime — **verification pending after fixture fix**
- Production-style Redis path — **verification pending**
- Calling runtime — **verification pending after fixture fix**
- Storage/data integrity — BLOCKED until required realtime/calling verification is complete


## 2026-10-05 — Authoritative QA inventory and release-gate discipline

### What we did

We stopped treating the QA work as a collection of commands that I have to remember manually. We inventoried the existing tests and separated them into:

- the **74-case full local integration suite**;
- the focused **authenticated realtime runtime** test;
- the focused **authenticated calling runtime** test;
- the future **Redis-backed production-style** verification;
- later external-provider and deployed-environment gates.

The full suite already contains 10 test files and 71 test functions, producing 74 collected cases because the generation-ceiling test is parametrized across four material types.

### Current evidence

- Full local QA: **74 passed, 0 failed, 3375 warnings**.
- Calling runtime: **4 passed in 3.31s** after replacing fixed/hard-coded runtime identities with disposable database-backed fixtures and preserving real authentication.
- Focused realtime runtime: the command has been part of the verification sequence, but the exact latest numeric result is not preserved in the current notes. We will not invent one. This is an evidence-quality lesson in itself.
- Redis-backed runtime path: still a distinct gate because the full local suite intentionally sets `REDIS_URL=memory://`.

### Why we are not simply adding more tests

The repository already has substantial coverage. The problem is not “more test files” by itself.

The real goal is:

**student action -> frontend -> HTTP/Socket.IO -> Flask -> service logic -> PostgreSQL/storage -> background worker -> response/realtime event**

A master QA command should therefore orchestrate existing tests and add only the missing true end-to-end behavior. Duplicating the same assertions in another file would make maintenance harder without increasing confidence.

### New QA rule I learned

A test can be:

- implemented;
- executed;
- passed;
- production-proven.

Those are four different claims.

For example, the 74/74 suite proves strong local integration behavior, but it deliberately uses an in-process Redis mode for its realtime tests. That does not prove the separate multi-process Redis/chat-worker deployment path.

### The release gate we are building

The eventual single command will report these gates:

1. Environment/database
2. Authentication/session
3. Authorization/ownership
4. Economics
5. AI runtime
6. Realtime/E2EE
7. Calling
8. Storage/data integrity
9. PWA/offline
10. Failure/concurrency

Each gate should reuse the repository's existing focused tests. The overall result is GREEN only when every required gate has passing evidence.

### Important economics lesson

The economics gate is not merely “the plan constants are correct.”

It must trace the student's actual entitlement lifecycle:

**plan selected -> payment/provider result -> fulfillment/activation -> allowance granted -> AI request -> exact usage charged -> remaining allowance -> hard stop at limit -> expiry/future-start boundary**

That is the level of evidence needed for the question: “Does a paying student actually receive exactly what they paid for, and does it end exactly when the contract says it ends?”

### Important runtime lesson

The focused calling test exposed a real source-of-truth problem: frontend calling behavior and test expectations can survive while backend signaling handlers disappear. The correct response was to restore the real authenticated backend contract, not to weaken the test.

The focused runtime fixtures also taught another lesson: tests should create the database identities they depend on. Hard-coded user IDs and session versions are not stable test fixtures.

### Next step

The next implementation step is to create the single master local runtime QA orchestrator around this inventory. It should:

- run the existing suites in a known order;
- print a named result for each gate;
- stop or continue according to dependency rules;
- preserve exact command/results;
- distinguish skipped, failed, and passed gates;
- avoid duplicating business assertions.

Only after that local gate is stable should we treat external-provider QA and deployed launch smoke as the next layers.


## 2026-10-05 — Focused realtime runtime verification completed

### What we did

We rebuilt the current `main` Docker application from scratch, force-recreated the application container, installed the test requirements, and reran the previously unpreserved focused realtime runtime gate.

The exact command was:

    docker compose -f docker-compose.vps.yml exec -e REDIS_URL=memory:// app python -m pytest scripts/test_realtime_runtime.py -q

### Result

    .........                                      [100%]
    9 passed in 2.98s

### What this proves

The focused authenticated Socket.IO runtime gate is now **GREEN**.

The 9 cases verify:

- unauthenticated socket rejection;
- conversation membership enforcement;
- member join/presence;
- repeated join protection;
- disconnect presence;
- multi-tab presence;
- explicit leave behavior;
- authenticated typing/read/message dispatch;
- non-member leave authorization.

The tests use disposable real database users and their current session versions, so the authentication boundary remains real.

### Important boundary

This run uses:

    REDIS_URL=memory://

That is intentional for the in-process Flask-SocketIO test client. It proves the focused authenticated realtime behavior, but it does **not** prove the production-style multi-process Redis/chat-worker path.

### Current release-gate evidence

- Full local integration suite: **74 passed, 0 failed, 3375 warnings — GREEN**
- Focused realtime runtime: **9 passed in 2.98s — GREEN**
- Focused calling runtime: **4 passed in 3.31s — GREEN**
- Redis-backed production-style realtime path: **NEXT / NOT YET PROVEN**

### Next step

The next local test should verify the real Docker Redis path and dedicated chat worker without duplicating the already-green Socket.IO assertions.

The question is now:

**Can a realtime event/message traverse the actual Redis-backed multi-process architecture, with PostgreSQL remaining the durable source of truth and the dedicated chat worker consuming/recovering Redis Stream work correctly?**

No paid infrastructure, VPS migration, GPU purchase, or production deployment is part of this gate.


## 2026-10-05 — Prepared the real Redis chat-worker gate

### What we changed

We moved to the next realtime question: **does the actual Redis-backed background worker path work, rather than only the in-process Socket.IO test path?**

I added:

    scripts/test_redis_chat_worker_runtime.py

The script starts the real chat_event_worker.py process with isolated Redis Stream/group names, puts a controlled chat event into the real Redis Stream, and waits for two pieces of evidence:

- the worker acknowledges the Redis Stream entry;
- the worker publishes the corresponding chat:message event onto the prepza-realtime Socket.IO Redis channel for the correct room.

### Why this matters

The previous focused realtime result was:

**9 passed in 2.98s**

but it deliberately used:

    REDIS_URL=memory://

That proved authenticated Socket.IO behavior and realtime authorization, but it did not prove the production-style Redis Stream/worker path.

The new test targets that missing boundary.

### What I learned

A realtime architecture can have several separate hops:

    PostgreSQL persistence
        ↓
    Redis Stream
        ↓
    chat-worker
        ↓
    Socket.IO Redis message queue
        ↓
    realtime server
        ↓
    connected browser

A test must say exactly which hops it proves. We should not call the entire chain green just because one in-process Socket.IO test passes.

### Current status

**Redis-backed worker gate: PREPARED / NOT YET EXECUTED.**

After refreshing local main, run the standard rebuild/install loop and then:

    docker compose -f docker-compose.vps.yml exec app python scripts/test_redis_chat_worker_runtime.py

The final browser-facing multi-process delivery check will come after this worker/Redis gate.

### Interview-ready explanation

> I separated the realtime tests by boundary. The first suite verifies authenticated Socket.IO behavior in-process. The next runtime test starts the real Redis-backed chat worker, injects an event into a Redis Stream, verifies acknowledgement, and verifies publication onto the Socket.IO Redis channel. This lets me prove each distributed-system hop instead of claiming the whole architecture works from a single test.


## 2026-10-05 — Real Redis chat-worker runtime gate passed

### Exact command

    docker compose -f docker-compose.vps.yml exec app python scripts/test_redis_chat_worker_runtime.py

### Exact result

    PASS: real Redis chat worker consumed and acknowledged the event
    PASS: worker published chat:message onto prepza-realtime for the conversation room
    PASS: Redis stream entry 1791203715146-0 was processed

### What this proves

The dedicated Redis-backed chat-worker path is now **GREEN**.

We proved the actual Docker Redis service was reachable, the real `chat_event_worker.py` consumed a controlled Redis Stream event, acknowledged it, and published the corresponding `chat:message` event onto the `prepza-realtime` Socket.IO Redis channel for the correct conversation room.

This is stronger than the earlier `REDIS_URL=memory://` focused Socket.IO tests because it exercises the real background worker and Redis infrastructure.

### What remains

We still need to prove the final client-facing distributed hop:

    Redis publication
        ↓
    separate realtime container
        ↓
    connected Socket.IO client

Do not call the complete multi-process realtime path green until that test passes.

### Next test

A dedicated script was added:

    scripts/test_redis_realtime_client_runtime.py

Run it with:

    docker compose -f docker-compose.vps.yml exec app python scripts/test_redis_realtime_client_runtime.py

It creates disposable authenticated users and a real database-backed conversation, connects a real Socket.IO client to the separate `realtime` service, starts the real chat worker with an isolated Redis Stream/group, injects one controlled event, and verifies the client receives `chat:message`.

This is deliberately a new boundary test, not a duplicate of the already-green 9-case authenticated Socket.IO suite.


### 2026-10-05 — Cross-process client test harness correction

The first run of:

    docker compose -f docker-compose.vps.yml exec app python scripts/test_redis_realtime_client_runtime.py

did not reach Redis, Socket.IO, authentication, or the realtime process. It stopped immediately with:

    ModuleNotFoundError: No module named 'app'

Root cause: Python's script import path was `/app/scripts`, but `app.py` lives at `/app/app.py`.

This was a test harness defect. The script has been corrected to insert the repository root into `sys.path` before importing Prepza modules.

Status remains **NOT YET PROVEN** for the final Redis → separate realtime process → real Socket.IO client hop. No production or paid infrastructure change was made.


## 2026-10-05 — Cross-process realtime client delivery gate passed

### Exact command

    docker compose -f docker-compose.vps.yml exec app python scripts/test_redis_realtime_client_runtime.py

### Exact result

    PASS: real Socket.IO client connected to the separate realtime process
    PASS: authenticated client joined the real database-backed conversation
    PASS: Redis Stream -> chat-worker -> Redis Socket.IO queue -> realtime process -> client delivered chat:message
    PASS: Redis stream entry 1791205395549-0 was acknowledged

### What this means

We have now proven the missing final local distributed realtime hop. The test used the actual Docker Redis service, the actual `chat_event_worker.py`, the actual separate `realtime` container, and a real authenticated Socket.IO client.

The path tested was:

    Redis Stream
        ↓
    chat-worker
        ↓
    Redis Socket.IO queue
        ↓
    separate realtime process
        ↓
    connected Socket.IO client

The client joined a real PostgreSQL-backed conversation and received the expected `chat:message`. The Redis Stream entry was acknowledged, so the worker did not merely publish and leave the job pending.

### Why this is important

Previously we had three separate pieces of evidence:

- 74/74 full local QA;
- 9/9 focused authenticated realtime tests using `REDIS_URL=memory://`;
- the real Redis chat-worker gate.

Those did not, by themselves, prove the complete multi-process client-facing path.

This test closes that gap for the controlled local Docker scenario.

### Debugging lesson from the failed first attempt

The first cross-process test attempt failed with:

    ModuleNotFoundError: No module named 'app'

The failure happened before any Redis, authentication, Socket.IO, or realtime assertion. Git and the local working tree already contained the import-path correction, but the running Docker image still contained the older script.

We therefore rebuilt the app image with `--no-cache`, recreated the relevant containers, verified the corrected script inside `/app/scripts/`, and reran the test.

The corrected container then passed all four assertions.

### Current release-gate evidence

- Full local integration: **74 passed, 0 failed, 3375 warnings — GREEN**
- Focused realtime: **9 passed in 2.98s — GREEN**
- Focused calling: **4 passed in 3.31s — GREEN**
- Redis-backed chat worker: **GREEN**
- Redis-backed cross-process client delivery: **GREEN**

### What is still not proven

This closes the local Docker distributed realtime gate, but it is not the same as proving a public production deployment. We still need later environment-level evidence for things such as real browser/PWA behavior, external provider integrations, internet/network conditions, load behavior, backups/restore, and the actual deployed environment.

No paid VPS migration, GPU purchase, or production infrastructure change was made by this test.


## 2026-10-05 — Real browser-to-browser WebRTC gate prepared

### What we are testing next

The backend calling signaling gate is green, but I do not want to call calls fully end-to-end until two actual browser instances exchange real WebRTC media.

The new test is:

    scripts/test_browser_webrtc_runtime.py

It uses two independent Chromium contexts with fake microphone/camera devices, real Prepza login sessions, the real calling UI event, the real Socket.IO signaling path, and real browser `RTCPeerConnection` objects created by `CallExperience.tsx`.

### Exact host commands

Install the browser test dependency once:

    python -m pip install playwright
    python -m playwright install chromium

Keep the normal Docker stack running, then from the repo root run:

    python scripts/test_browser_webrtc_runtime.py

### What a green result will mean

A green result will prove, locally:

- two independent real browsers authenticate;
- the caller starts the real calling experience;
- the callee receives and accepts the call;
- offer/answer/ICE signaling traverses the real Socket.IO backend;
- both browsers reach the application's **Connected** state;
- both browsers receive a live remote audio MediaStream track.

That is the missing evidence for the statement **"calling works end-to-end locally."**

### Historical status

**PREPARED / NOT YET EXECUTED** at the time of this entry. Later entries document the subsequent browser-gate attempts; the current browser-to-browser media gate remains **NOT YET PROVEN**.

### Next release gate after browser calling

If this browser WebRTC gate passes, the next release gate is **Storage/Data Integrity**, with emphasis on the launch-readiness requirement that the database and uploaded/generated data are actually recoverable.

The repository launch sequence explicitly requires a successful database restore, backup + restore + rollback rehearsal, and proven storage recovery before launch-ready status. The current launch-readiness document also says R2 support exists but legacy Supabase Storage fallback remains, so we should verify the real backup/restore and storage paths rather than assuming the provider abstraction is enough.

The likely local sequence after the browser gate is:

1. PostgreSQL backup creation.
2. Disposable restore into a fresh database.
3. Restore verification against important Prepza tables/relationships.
4. Storage/object recovery verification for the provider-neutral storage layer.
5. Then PWA/offline browser behavior and failure/concurrency evidence where still missing.

No VPS migration or paid infrastructure change is part of this work.


## 2026-10-05 — Browser WebRTC gate hit test-harness defects

The first real browser execution was useful even though it did not reach WebRTC.

It proved:

- the host Playwright/Chromium setup works;
- the script can create real disposable users/conversation data;
- two independent browser contexts can authenticate against the running Prepza app.

It then failed on an incorrect assumption in the test:

    KeyError: 'id'

The cleanup code also failed because login created `user_key` records that must be removed before deleting the disposable users.

I corrected both issues directly on `main` in:

    f3eb880c718f1f564bca83829bb62f3fddbd2786

### Important interpretation

This is not evidence that calls fail. It is not evidence that calls pass either. The script stopped before the actual WebRTC negotiation/media portion.

Current calling gate remains:

- authenticated calling/signaling: **GREEN (4/4)**
- real browser-to-browser media: **NOT YET PROVEN**

### Next action

Refresh local `main` so the corrected browser gate is inside the working checkout, then rerun the browser gate. Do not proceed to Storage/Data Integrity until this gate either passes or exposes a real application defect that needs fixing.

## 2026-10-05 — Browser WebRTC harness corrected: local session and cleanup

The browser calling gate reached the real browser layer but was blocked by test setup rather than by WebRTC itself.

The important discovery was the Flask session-cookie configuration:

    SESSION_COOKIE_SECURE = True

The browser test was using `http://127.0.0.1:5000`. For this local browser test, the safer origin is `http://localhost:5000`, where Chromium treats Secure cookies as usable on the localhost development origin.

The test also had a Python f-string mistake in its cleanup SQL. The SQL parameter dictionary needed escaped braces because the surrounding Docker fixture code is itself an f-string.

### What we changed

- Default browser test URL: `http://localhost:5000`.
- Login helper now verifies the resulting authenticated session through `/me`.
- The callee ID used for signaling comes directly from that verified authenticated session.
- Cleanup dictionary braces are escaped correctly.
- `playwright>=1.55,<2` is now declared in `requirements-test.txt`.
- Chromium remains a separate browser installation, not a production dependency.

### Why this is a good test design

The test should not print "authenticated" merely because `POST /login` returned success. It should prove that the browser can subsequently use the session for an authenticated request.

Interview-ready explanation:

> "The first browser test was too optimistic because it treated a successful login response as proof that the browser session was usable. I changed it to verify the authenticated session with the real `/me` endpoint before starting the call. I also fixed the disposable-fixture cleanup path and made the browser dependency explicit in the test requirements."

### Current status

**Browser WebRTC media: NOT YET PROVEN.**

The next execution is the same browser gate, now with the corrected local-origin/session handling.


## 2026-10-05 — Browser WebRTC gate: session harness passed, call UI handoff now blocked

The corrected browser gate was executed after refreshing `main` and installing the declared test dependencies.

### Dependency installation clarification

The requirements were intentionally installed in **two different environments**:

1. `docker compose ... exec app python -m pip install -r requirements-test.txt`
   - installs the Python test dependencies **inside the Docker app container**;
   - this keeps container-side pytest/runtime scripts reproducible.

2. `python -m pip install -r requirements-test.txt`
   - installs the same test dependencies in the **Windows host Python environment**;
   - this is required because `scripts/test_browser_webrtc_runtime.py` is deliberately a host-side Playwright test that launches Chromium on Windows and connects to the Dockerized application.

3. `python -m playwright install chromium`
   - installs the actual Chromium browser binary for the host-side Playwright package;
   - pip installs the Python Playwright library, but does not install the browser binary itself.

Installing the requirements twice was therefore **not duplicate work in the same environment**. It synchronized both environments needed by this particular test.

### Why the corrected test got further this time

The previous run failed at `/me` with HTTP 401. The corrected test changed its default browser origin from `http://127.0.0.1:5000` to `http://localhost:5000` and verifies the authenticated session immediately after login.

This run reached:

    PASS: disposable browser-call users and conversation created
    PASS: two independent real browser contexts authenticated

That means the previous session/authentication harness problem is resolved. The test now reaches the actual call UI stage.

### New result

The test then failed waiting 10 seconds for:

    get_by_role("button", name="Accept call")

Current result:

**Browser WebRTC media: NOT YET PROVEN.**

This is not yet evidence that WebRTC media is broken. The test has reached the call-incoming UI boundary, but the expected accessible button was not visible. The next investigation is to inspect the actual incoming-call UI/event flow and make the browser test target the real current UI contract rather than assuming the button text/role.

The previous `/me` failure is therefore GREEN/corrected; this is now a new browser-call test/UI contract investigation.


### 2026-10-05 — Browser WebRTC gate: instrumented incoming-call UI timeout

The latest browser gate reached real browser authentication but timed out waiting for the callee's `Accept call` button. Rather than changing the selector blindly, the test was instrumented to print the callee's visible button labels and visible body text when that timeout occurs. This will distinguish a stale/incorrect test selector from a real failure to render or deliver the incoming-call UI.

Change committed directly on `main`: `f9c15426b4ed352503e453a837d08880dffbeb23` (`test: diagnose browser call accept UI`).

The WebRTC browser-to-browser gate remains **NOT YET PROVEN**. No storage/data-integrity gate should start until this browser call path is resolved and rerun.


### 2026-10-05 — Browser WebRTC gate: real onboarding blocker identified

The instrumented browser run reached real authentication but the callee page rendered `1/4 Finish setting up` and no buttons. The visible page also reported that the university was not found. This proves the timeout was not an incorrect `Accept call` selector: the disposable test account was being held in the real first-run onboarding flow, so the chat/call shell was never mounted and no incoming-call UI could exist.

The browser fixture has now been corrected to use an existing active university and active program from the real database when creating its disposable caller/callee accounts. It still uses the normal login and onboarding state; it does not bypass onboarding or inject a fake call UI.

Change committed directly on `main`: `623e7ae4d06d8b9cacd3781f49f335f2b4977b05` (`test: satisfy onboarding in browser call fixture`).

Result classification: **TEST-HARNESS FIX / REAL APP BEHAVIOR EXPLAINED**. The WebRTC browser-to-browser gate remains **NOT YET PROVEN** until the corrected fixture reaches the call UI and completes the actual media test.

Important lesson: a successful `/login` response is not sufficient evidence that a real Prepza user has reached the authenticated application shell. The browser gate must satisfy the same onboarding prerequisites a real user must satisfy.


## 2026-10-05 — Browser WebRTC gate: fixture error-formatting defect

The latest browser WebRTC run did not reach Chromium, login, calling, or WebRTC. It stopped while creating the disposable database fixture with:

    NameError: name 'university' is not defined

This was another **test-harness defect**. The browser fixture is generated inside an outer Python f-string. The inner generated fixture contained an f-string error message using `{university.id}`. The outer f-string evaluated that expression immediately, before the generated fixture had executed its university lookup.

So the important distinction is:

- the real onboarding fix from the previous run remains valid;
- the active-university/active-program lookup was not actually reached in this run because fixture source generation failed first;
- this run provides no evidence for or against WebRTC, calling signaling, or browser media.

The correction was committed directly on `main` as:

    2a256a54628fa01a3059fc3ab385affd2e80c95c

The error message now uses string concatenation instead of an inner f-string expression, so the generated fixture can execute the database lookup normally.

### Current status

**Browser WebRTC media: NOT YET PROVEN.**

The next execution should be the same browser gate after refreshing to this commit. We should not move to the storage/data-integrity release gate until this browser call path either passes or exposes a genuine application defect.


## 2026-10-05 — Browser WebRTC gate: local reference-data prerequisite missing

The corrected browser WebRTC fixture reached its real database prerequisite check and failed with:

    RuntimeError: Container fixture command failed:
    RuntimeError: No active university exists for browser WebRTC fixture

This means the previous outer-f-string defect is fixed and the fixture is now executing normally. The test has still not reached Chromium or WebRTC media.

Repository inspection found `seed_universities_and_programs.py` on main and it is specifically designed to seed the university/program catalog. It is idempotent: existing universities are matched by exact name and existing programs by `(university_id, name)`, so rerunning it does not intentionally duplicate the catalog.

The correct next action is to initialize the local QA database using that existing seed script, rather than modifying the browser test to invent fake reference data. After seeding, rerun the browser WebRTC gate unchanged.

### Current release-gate status

**Browser-to-browser WebRTC media: NOT YET PROVEN.**

The failure is classified as **LOCAL TEST-ENVIRONMENT PREREQUISITE**, not an application defect. Do not advance to the storage/data-integrity release gate until the browser call/media path passes or exposes a genuine application failure.


## 2026-10-05 — Browser WebRTC gate: reference data fixed; call UI mount + cleanup defects exposed

The local database was correctly initialized using `seed_universities_and_programs.py`: 103 active universities and 15,038 active programs now exist. This confirms the earlier reference-data blocker was only local test-environment initialization.

The next browser run proved both disposable users could authenticate in independent Chromium contexts. It then timed out waiting for the callee's Accept button. The debug page was the authenticated Home screen, which led to a repository-level finding: `CallExperience` is mounted inside `WhatsAppChatExperience`, not globally on the Home shell. Therefore the browser fixture was authenticating correctly but was not opening the conversation route that mounts the incoming-call UI.

The cleanup phase also found a real test-harness dependency: first-run browser use creates `study_streak`, so the disposable users cannot be deleted until those dependent rows are removed. That is a fixture cleanup issue, not a production FK defect.

I fixed the browser gate on main to open the real conversation route in both contexts and to delete `study_streak` rows before deleting the disposable users.

Commit: `32d58d6612731e8129546d49c302887b20c7b71a`.

**Current release-gate status: Browser-to-browser WebRTC media NOT YET PROVEN.** The next run is the first clean attempt after these two harness corrections.


## 2026-10-05 — Chat/calling UX audit: findings and first redesign pass

I audited the actual active chat/calling code before changing the WebRTC test. The key finding is that the calling UI was not designed as a global app-level communication layer. CallExperience lived inside WhatsAppChatExperience, and a second copy existed in the legacy chat-detail component. That makes incoming-call behavior depend on which screen is mounted and risks duplicate Socket.IO listeners.

The desired Prepza contract is now explicit:

1. A logged-in student has one global CallExperience mounted by the main app shell.
2. A caller can start a call from the real chat UI.
3. A callee can be on Home or another Prepza screen and still receive the incoming-call surface.
4. Offline/unreachable recipients must not leave the caller stuck on Calling… forever.
5. Outgoing calls have a bounded no-answer window; incoming calls also expire if ignored.
6. Functional UI controls use custom SVG icons and accessible labels, never Unicode emoji/symbols as the actual button graphics.
7. User-entered emoji reactions are still allowed because they are message content, not application controls.
8. The browser gate must exercise the real UI button rather than dispatching a synthetic start-call event when a real button is available.

The first implementation pass moved CallExperience to the app shell, removed the duplicate chat-mounted instance, added bounded Socket.IO acknowledgements, added recipient-delivery detection, added no-answer/unavailable handling, and replaced call-control Unicode glyphs with custom SVG controls.

The backend currently rejects call invites unless the conversation contains exactly two active participants. Therefore I am not pretending group calling is implemented yet. The next design phase should specify participant selection, add-person behavior, group call state, call history, and the server-side call state model before implementing group calls.

Current status: redesign committed to main; local build/browser verification still pending.


## 2026-10-05 — Build failure from source-transformer drift

The first local rebuild after the global calling redesign exposed an important repository pattern: the frontend build runs many source transformation scripts before Vite. `apply_call_history.py` still searched for the old one-line `call:incoming` handler and therefore stopped the build with `CALL_HISTORY_FAILED: incoming handler missing`.

This was not a Docker, pnpm, or dependency failure. `pnpm install --frozen-lockfile` completed successfully; the failure occurred inside the project's own prebuild transformation chain. The transformer has now been updated to recognize the redesigned incoming-call handler and to skip duplicate history insertion on subsequent runs. This is exactly the kind of source-of-truth reconciliation the local production-style build is intended to catch.

Do not treat the containers started after the failed build as proof of the new frontend. Rebuild the app image after refreshing `main`, then run the frontend build and browser gate again.

## 2026-10-05 — Lesson: the source-transformer build gate is now green

### What happened

After the previous calling redesign, the Docker build had failed inside the frontend prebuild chain with:

    CALL_HISTORY_FAILED: accept handler missing

We refreshed the checkout to origin/main and rebuilt the app image. The current commit is **c09c7eb** (fix global call realtime listener dependency). The complete Docker build finished successfully: **22/22 steps**, including the frontend command:

    pnpm install --frozen-lockfile && pnpm run build

The final image was exported as prepza-app:latest.

### Why it mattered

The failure was caused by drift between a source transformation script and the redesigned CallExperience.tsx. That meant the code could look valid while the actual production-style build could still fail. The successful rebuild proves that this source-transformer mismatch is no longer blocking the image build.

### What I learned

A build pipeline can contain more than the compiler/bundler. Prepza's frontend build also runs repository-specific transformation scripts. Those scripts are part of the real source-to-runtime contract and must remain compatible with source-code refactors.

A simple mental model is:

    source code -> prebuild transformations -> Vite build -> Docker runtime image

If any stage breaks, the application is not deployable even when the TypeScript itself looks reasonable.

### Evidence

- git reset --hard origin/main reached c09c7eb.
- Docker reported [+] build 1/1 and Image prepza-app Built.
- The frontend build step completed rather than stopping at CALL_HISTORY_FAILED.
- Runtime image creation and export completed successfully.

### Interview-ready explanation

> After redesigning the calling UI, the Docker build exposed a source-transformer compatibility problem. I traced the failure to the prebuild transformation layer rather than Docker or pnpm. After reconciling the transformer with the new source structure, I rebuilt from the exact main commit and verified the full 22-step image build succeeded. I still treat runtime and browser tests separately because a build proves packaging, not behavior.

### Next step

Recreate the app/realtime/chat-worker services from the newly built image, then run the full local QA and the real browser WebRTC gate. The browser calling gate remains **NOT YET PROVEN** until it actually establishes browser-to-browser media.


## 2026-10-05 — Lesson: a green full QA suite means the rebuilt runtime still matches the application contracts

### What happened

After recreating the production-style Docker services from the newly successful app image, I ran the complete local QA runner. The disposable QA database was migrated with Alembic and the full suite finished with **74 passed, 0 failed in 54.89 seconds**.

### Why it matters

This is stronger evidence than simply seeing containers in a `Started` state. Container startup proves processes launched; the 74/74 suite proves the running application still satisfies a large set of real HTTP, database, authorization, economics, AI, E2EE, and realtime contracts after the rebuild.

### Important economics lesson

The suite includes `test_student_economics_entitlement_lifecycle_and_quota_truth`. That means the current green result is meaningful for the requirement that Prepza's Free/Plus/Pro entitlement lifecycle and remaining AI quota are enforced according to the tested contract, including expiry/future-start boundaries and per-request ceilings. It does **not** mean live Paystack fulfillment, live OpenAI billing, or every production provider integration has been proven.

### Warning interpretation

The **3375 warnings are not failed tests**. Most are deprecation warnings for `datetime.utcnow()`; there is also legacy SQLAlchemy `Query.get()` usage. These should become technical-debt cleanup work, but they are not a reason to mark this QA run red.

### Interview-ready explanation

> After rebuilding and recreating the production-style services, I ran the full local integration suite against a disposable PostgreSQL QA database. Alembic upgraded the database successfully and all 74 collected cases passed. That gives me evidence that the rebuilt runtime still satisfies the application's route, authorization, economics, AI, E2EE, and realtime contracts. I keep the browser WebRTC and external-provider gates separate because passing integration tests does not prove real browser media or live third-party services.

### Current status

The full local QA gate is **GREEN**. The next unresolved release gate remains the real browser-to-browser WebRTC test; after that, continue with storage/data-integrity and controlled external-provider verification.


## Browser WebRTC gate — first host run (2026-10-05)
- The first real-host run reached three green setup checkpoints: fixture creation, independent browser authentication, and caller conversation navigation with callee remaining on Home.
- It then failed while waiting for the caller's real `Start voice call` control (30s Playwright timeout).
- This is currently classified as a **test/render synchronization failure**, not as proof that WebRTC signaling or media is broken. The call button is rendered conditionally after the conversation detail and peer identity are loaded, while the test previously used only a fixed 1.2s delay.
- `scripts/test_browser_webrtc_runtime.py` was hardened on `main` to wait explicitly for that control for up to 15s and emit diagnostic caller UI text/buttons if it remains absent.
- Commit: `aa67d88d326e4518606197d4569ffd0cf8ec427b`.
- Next step is to rerun the browser gate; do not classify the WebRTC path green until the real call reaches Connected and both browsers expose live remote audio tracks.


## Browser WebRTC gate — chat-list visibility failure and fix (2026-10-06)
The browser gate reached a useful boundary before failing: the disposable conversation existed in PostgreSQL and `GET /chats` returned it with HTTP 200, so authentication, session cookies, conversation creation, and server-side chat visibility were functioning. The failure was in the frontend shell: `WhatsAppChatExperience` was mounted for the Chats screen but started with `visible=false`; its own list request was marked internal, so the observer that could set visibility never saw that request. The API row also exposed a null direct-chat name, which the UI did not handle safely. This is a frontend state/data-shaping bug, not evidence of a WebRTC or realtime transport failure.

Commit `a9300823f592f205ce91f773c7ed82273108ba9f` fixes the boundary by making the mounted Chats experience visible immediately, resolving unnamed direct-chat rows from authoritative conversation participants, and making chat-name filtering/rendering null-safe. The browser WebRTC gate must be rerun before calling calling UX/browser media readiness green.


### 2026-10-06 — Browser WebRTC gate build regression and source fix
The browser gate exposed a second-layer source/build issue after the earlier chat visibility diagnosis. The `/chats` API was still healthy, but the Docker frontend build failed before the browser test could use the rebuilt image. TypeScript reported `visible` and `setVisible` as undefined in `WhatsAppChatExperience.tsx`, plus `last_message` missing from `ChatSummary`. Inspection showed the visibility-state explanatory comment contained literal `\\n` text, swallowing the state declaration as part of the comment. The summary type also needed the optional `last_message` property because the hydration/render path reads and writes it. Fixed directly on `main` in commit `18aff73`. Next gate: sync `main`, rebuild the app image, confirm TypeScript/Vite build passes, then rerun `scripts/test_browser_webrtc_runtime.py` to continue toward the actual two-browser media test.


### 2026-10-06 — Lesson: inspect the actual checked-out source when a supposedly fixed build error persists

The first attempted fix for the chat visibility declaration appeared to be committed as `bd3e5fb`, but the local source inspection showed that the file still contained a literal `\n` inside the explanatory comment:

    // legacy direct-navigation detection and must not be the visibility gate.\n  const [visible, setVisible] = useState(true)

Because the declaration was swallowed by the comment, TypeScript correctly reported both `visible` and `setVisible` as undefined.

The important debugging lesson was to stop making assumptions from the commit message and inspect the exact source that Docker was compiling. `grep`, `sed`, and `git diff` exposed the remaining literal characters immediately.

The correction was then made directly in `frontend/src/crypto/WhatsAppChatExperience.tsx`, replacing the literal `\n` with a real newline. `git diff --check` returned clean, and the subsequent Docker build completed all **22/22 steps successfully**.

### Why this matters

The production-style Docker build is testing the actual source-to-image path:

    checked-out source
        -> frontend prebuild transformations
        -> TypeScript
        -> Vite
        -> frontend/dist
        -> Python runtime image

A green commit message is not evidence that every byte of the checked-out source is correct. The compiler and Docker build remain authoritative boundaries.

### Current lesson

The chat visibility source issue is now resolved at the compiler/build boundary.

The next debugging boundary is different: the browser harness previously reached authentication but received HTTP 429 from `/me`. That should be investigated as a rate-limiter/test-isolation problem before rerunning the browser WebRTC gate. It should not be incorrectly classified as a WebRTC failure.

### Evidence

- `git status --short`: only the intended `WhatsAppChatExperience.tsx` source correction was modified.
- `git diff --check`: no errors.
- Docker build: **22/22 steps completed**.
- `prepza-app:latest`: successfully exported.
- TypeScript no longer reports the `visible`/`setVisible` errors.

### Interview-ready explanation

> The browser test exposed a frontend build regression. Instead of assuming the previous fix had worked, I inspected the exact checked-out source and found that a literal `\\n` had swallowed the React state declaration inside a comment. I corrected the source, verified the diff was clean, and rebuilt the production-style Docker image. The full 22-step build then passed. I now separate that build boundary from the remaining browser rate-limit and WebRTC media gates.


## 2026-10-06 — Study Hub study-time design decision

The Study Hub study-time architecture is now captured in `designstudytime.md` before implementation changes are made.

The key decision is to treat **Study Hub as one learning activity system**, not as a collection of independent document timers.

A student can move from Document A to Document B to a quiz and back to Document A while the same Study Hub learning clock continues. The current document, page, and feature are context. They can be retained for analytics, but they must not become separate authoritative clocks that can accidentally double-count time.

This is especially important because the repository already has a local Study Activity accumulator. The correct engineering move is to reconcile that existing mechanism with the backend rather than inventing another timer.

The target data flow is:

```
Study Hub UI
    -> one global activity tracker
    -> browser-persistent accumulated time
    -> low-frequency / lifecycle-triggered sync
    -> Flask validation + idempotency + Nairobi date + daily ceiling
    -> PostgreSQL aggregate
```

Redis remains infrastructure only and is not the source of truth for study time.

### Why batching is useful

The main benefit of accumulating locally for up to roughly an hour is reducing request and transaction frequency, not dramatically reducing database disk usage. PostgreSQL already aggregates StudyTimeLog data instead of storing one permanent row per heartbeat.

### Safety rule

The sync must be idempotent. If PostgreSQL commits a batch and the HTTP response is lost, retrying the same batch must not credit the student twice.

### Design still to verify in code

The current repository has more than one global activity heartbeat producer in addition to the Study Activity accumulator. These need to be consolidated so the final architecture has one clear Study Hub learning tracker and a separate broader product-activity mechanism.

Before freezing implementation, test:

- switching documents/features;
- inactivity and visibility;
- reload;
- offline/reconnect;
- duplicate sync;
- response lost after commit;
- concurrent sync;
- Nairobi midnight;
- daily 12-hour server ceiling;
- authorization/context validation;
- 400 active students.



## 2026-10-06 — Study Hub implementation notes

The implementation has moved from design into code on main. The backend now accepts an absolute daily Study Hub total and only advances the PostgreSQL total by the forward difference, so retrying the same total is safe. The authenticated user's row is locked before reading/creating/updating the Study Hub row, which serializes concurrent first-sync and update races for one account.

The old per-document heartbeat is retired. Historical StudyTimeLog data is consolidated by migration into one study_hub row per user/day so previous study time is not silently lost. The browser tracker is global across Study Hub learning screens; changing documents or features changes context without creating another clock. The old studyActivity module is only a compatibility facade.

Product analytics remains a separate activity concept. Its CSRF token is cached so the analytics loop no longer fetches /me every minute.

At implementation time this was intentionally not QA-green. The subsequent runtime gate has now passed 6/6. The remaining Study Hub evidence is browser/offline lifecycle behavior and later performance testing; the 400-active-student test remains deferred until functional and browser gates are green.


## 2026-10-06 — Study Hub regression audit

A regression audit was performed after the Study Hub implementation exposed multiple failures that were not adequately protected by CI.

### Findings

1. `scripts/test_study_time_runtime.py` was introduced with the Study Hub work, but no GitHub Actions workflow was running it. The existing realtime runtime workflow covers realtime/calling/chat tests only and uses SQLite, which is not sufficient to prove PostgreSQL `with_for_update()` concurrency semantics.
2. The initial `chat_interactions.py` schema-mutation removal correctly removed runtime PostgreSQL DDL, but also removed the `app` import while Flask request hooks still referenced `@app.before_request`/`@app.after_request`. This caused a real application boot regression (`NameError: app is not defined`). Commit `18ed81a` restores the import without restoring runtime DDL.
3. The Study Hub auth/CSRF runtime test expected `401` for an unauthenticated request, while the route had `@require_csrf` before its in-function authentication check. Because decorators execute first, the observed response was `403`. The route has now been corrected to use `@login_required` before `@require_csrf`, matching the established contract documented by `require_csrf`.
4. Earlier stale PostgreSQL lock chains were traced to obsolete runtime `ALTER TABLE` statements in `chat_interactions.py`, not to the Study Hub reconciliation locking logic itself. Those statements are now removed; Alembic owns the schema.

### Regression-protection changes

- Added PostgreSQL-backed `.github/workflows/study-hub-runtime-regression.yml` to run the full Study Hub runtime suite after canonical Alembic migrations.
- The workflow is path-scoped to the Study Hub backend/runtime test, Alembic/schema, requirements, and workflow itself.
- The Study Hub runtime gate now exercises the same database family required for the production concurrency contract instead of relying on SQLite.

### Freeze status

Still **not green** until the corrected route passes all six runtime tests locally and the new CI workflow completes successfully. No VPS migration or performance freeze should happen before that gate is green.


## 2026-10-06 — Documentation reconciliation: current release truth

The three release documents are now synchronized around one rule: historical notes remain historical, while current status is determined by the latest preserved evidence.

### Current evidence

- Full local PostgreSQL/Alembic QA: **74 passed, 0 failed, 3375 warnings — GREEN**.
- Focused authenticated realtime runtime: **9 passed in 2.98s — GREEN**.
- Focused authenticated calling signaling runtime: **4 passed in 3.31s — GREEN**.
- Redis chat-worker gate: **GREEN**.
- Redis cross-process realtime client delivery: **GREEN**.
- Study Hub runtime reconciliation: **6 passed, 3 warnings — GREEN**.
- Production-style Docker frontend/app build: **GREEN** on the latest verified build.
- Browser-to-browser WebRTC media: **NOT YET PROVEN**.
- Browser/offline Study Hub lifecycle: **NOT YET PROVEN**.
- Storage/backup/restore: **NOT TESTED**.
- Full launch-contract CI after the latest changes: **NOT YET VERIFIED**.
- 400-active-student performance testing: **DEFERRED** until functional/browser gates are green.
- VPS/Render production deployment: **BLOCKED BY THE RELEASE FREEZE GATE**, intentionally.

### Documentation roles

- `actualtest.md` is the evidence ledger: what was actually executed and what each test proves.
- `notes.md` is the learning/engineering diary: why decisions and fixes happened, including historical snapshots.
- `docs/NEXT_STEPS.md` is the current execution plan: remaining work and its present status.

If a historical entry says a gate was pending, that statement describes the state at that time; it must not be interpreted as the latest status when a later evidence entry supersedes it.

### Freeze rule

No VPS migration, GPU purchase, or production launch work should be treated as the next step until the remaining browser/offline, storage/recovery, CI, integration, and final regression gates are complete.


## 2026-10-07 — Repeatable code-traced release QA system
The repository now contains a repeatable QA trace layer in qa/release_manifest.json, verified by scripts/qa_trace.py and gated by .github/workflows/release-qa-trace.yml.

The intent is to stop QA knowledge from living only in chat. Each release-scoped feature declares its frontend entry, backend route/logic, database ownership, runtime/browser tests and CI evidence. The trace verifier checks structural links; runtime tests remain the authority for behavioral correctness.

The current registry records Study Hub, E2EE identity, personal streak and Shared Streak. Shared Streak is explicitly not release-certified until its wiring, canonical schema ownership and runtime lifecycle are proven. E2EE identity has a dedicated gap for the observed 409 identity-replacement lifecycle. Personal streak needs deeper milestone/date-boundary/XP regression.

Current browser evidence was reconciled: the clean two-browser WebRTC gate is GREEN, including real Socket.IO signaling, RTCPeerConnection connection and live remote audio MediaStream tracks. The observed /keys/register 409 remains an E2EE identity lifecycle investigation, not a WebRTC failure.

The repository execution tracker (docs/NEXT_STEPS.md), evidence ledger (actualtest.md), engineering diary (notes.md) and Study Hub design record (designstudytime.md) are being kept synchronized so completed work and remaining work do not depend on conversational memory.


## 2026-10-07 — Persistent release-gate source of truth

The QA process has now been moved from conversation-only tracking into the repository. `qa/release_manifest.json` describes the code execution paths, `scripts/qa_trace.py` checks structural traceability, and `qa/release_status.json` records the current release state and evidence.

This distinction is intentional: a trace proves that we know where a feature executes; it does not prove the feature works. Runtime, browser, integration and CI evidence are still required before a release-scoped feature becomes GREEN.

The current release is **BLOCKED**, not because already-green subsystems are being reopened, but because required gates remain unfinished. Newly confirmed browser WebRTC/media evidence is GREEN. Remaining work is E2EE identity lifecycle, deeper personal streak regression, Shared Streak scope/wiring/certification, browser/offline Study Hub lifecycle, recovery/backup, cross-system journeys, CI verification and final clean regression.

From this point onward, when a gate changes state, update the repository status/evidence records on `main` rather than relying on chat memory. Historical entries remain historical; `qa/release_status.json` is the current machine-readable release truth.

## 2026-10-07 — E2EE gate correction

The first E2EE lifecycle run exposed test-harness issues rather than a confirmed product failure. Runtime cases were sharing a user fixture, cleanup nested a transaction, and the browser reload wait hit Chromium ERR_ABORTED after first-device registration had already passed. The tests were corrected without changing application E2EE behavior. E2EE remains IN PROGRESS until the corrected gates pass.


## 2026-10-07 — Offline content/artifact audit found and fixed a real replay gap

The existing green Study Hub clock test proved local time persistence, but source inspection showed that this was not enough to certify actual document/artifact offline use.

The important distinction is:
**offline metadata/state persistence is not the same as offline content usability.**

The repository's intended Study Hub package already stores complete document Blobs in IndexedDB and copies ready private generated artifacts into the generated-material store. The configured product limits are 75 MB per document, 250 MB total Study Hub document assets, 80 generated-material rows, 512 KiB per generated payload, 25 MB per audio object and 80 MB total audio cache.

The deeper audit found three defects in the artifact replay path:
1. `generationRequest()` checked `selectedMaterialId` before reading it from `prepza-open-material`, so the offline branch could never select the intended cached artifact.
2. `generatedMaterials.ts` rejected `/documents/<id>/materials/<id>` paths even though `studyHubOffline.ts` stored ready artifacts under exactly those paths.
3. Podcast offline save cached the binary audio but not the playback descriptor used by the podcast player to locate that binary cache.

These were corrected directly on `main` without weakening the tests or bypassing entitlement checks. Offline generation remains read-only: only already-ready private artifacts owned by the student are copied, and generation itself still requires connectivity.

New browser gate:
`scripts/test_browser_study_hub_offline_content.py`

It covers multiple documents, all generated material types, podcast binary audio, reload persistence, forbidden offline generation POSTs, and the exact application storage caps. The test is on `main` but still needs to be executed locally against the rebuilt Docker app.


## 2026-10-07 — Offline IndexedDB schema migration fixed before browser gate execution

The first execution of `scripts/test_browser_study_hub_offline_content.py` did not reach the document assertions. Chromium raised `NotFoundError` because `prepza-offline-v2` existed at IndexedDB version 3 with only the `savedStudyHub` object store. The Study Hub module and generated-material module shared the same database/version but each assumed its own stores had already been created. On a fresh first-use sequence, the first opener could therefore leave the other stores missing.

This was classified as a real application persistence/schema defect, not a reason to weaken the browser test. The shared offline database was migrated to version 4. Both offline modules now create all required shared stores during the v4 upgrade: `savedStudyHub`, `generatedMaterials`, and `generatedAudio`. Existing version-3 databases therefore receive the missing stores through the normal IndexedDB upgrade path.

The content/artifact browser gate remains **NOT TESTED** until the rebuilt frontend is exercised locally. This gate must prove the v4 migration and then the full three-document/document-Blob/generated-artifact/podcast/reload/no-generation-POST behavior.


## 2026-10-07 — Admin study-time visibility wired to the same authoritative clock

The admin Operations surface now distinguishes broad activity from actual Study Hub study time. The existing `last_active_at` metrics remain the DAU-style signal for "around Prepza". New admin study metrics read the authoritative `study_time_log` / `StudyTimeLog` records used by the student Profile/Study Activity endpoints.

Admin now receives: students who studied today, students who reached the 10-minute qualifying threshold today, total Study Hub seconds today, total Study Hub seconds across the last seven Nairobi study dates, and a top-50 table of students who are either recently active or have Study Hub time, showing today/7-day study time and last active time. Admin accounts are excluded from student study aggregates. The admin study date is explicitly calculated in `PREPZA_TIMEZONE` (default Africa/Nairobi), not PostgreSQL `CURRENT_DATE`, so the dashboard follows the same Nairobi day boundary as the study-time reconciliation system.

This is an implementation change, not yet a release-certified gate. The next runtime/browser proof must create a known student study total, verify the student's `/study-time` value, then verify the admin Operations response and UI report the same authoritative seconds; it must also cover offline reconciliation, concurrent sync idempotency, the 12-hour daily ceiling, Nairobi midnight, and admin/student separation.


## 2026-10-07 — Admin Study Hub time equality gate prepared

The admin Study Hub time dashboard is now backed by the same authoritative `StudyTimeLog` rows used by the student `/study-time` endpoint. I added `scripts/test_browser_admin_study_time.py`.

The gate covers: 25s online -> offline +20s -> reconnect at 45s; concurrent sync idempotency; the 12-hour ceiling; the Nairobi calendar day; admin exclusion; and two-student isolation. The browser portion uses authenticated Playwright student/admin contexts, while database mutations and concurrency run inside the real Docker app container against PostgreSQL.

While preparing this gate, we also found that `studyHubOffline.ts` declared shared IndexedDB version 4 but was still opening `prepza-offline-v2` at version 3. That could prevent the intended v4 migration when that module opened first. This was fixed on `main`; it now opens at the declared version 4. The offline content/artifact gate remains untested until the rebuilt frontend is exercised.

**Evidence status:** the admin equality gate is not release-certified yet. The test script is on `main` and is ready for local execution after the standard Docker rebuild.

**Interview explanation:** the student profile and admin dashboard should not calculate study time independently. They should read the same authoritative PostgreSQL record, with concurrency-safe reconciliation and the same daily ceiling.

## 2026-10-07 — Admin Study Hub gate: aggregate semantics versus test isolation

The first real execution of `scripts/test_browser_admin_study_time.py` produced four assertion failures and one teardown error. Source tracing showed that the failures did not yet prove a product regression: `admin_operations.py` intentionally computes `study_seconds_today` and `study_seconds_7d` as global sums across all non-admin students. The browser gate had accidentally assumed the local PostgreSQL database contained only its three newly-created fixture users.

The observed mismatches (155 vs 45, 43310 vs 43200, 140 vs 30, and 220 vs 110) are consistent with unrelated/stale student rows contributing to those global aggregates. The 12-hour ceiling is also a **per-student** daily ceiling, not a ceiling on the admin's aggregate across all students.

The correct QA invariant is therefore two-layered: the known fixture student's own admin row must exactly equal the authoritative `StudyTimeLog` value, while the global admin total must change by exactly that student's contribution and admin-account rows must not contribute. The browser gate has been corrected to reset its fixture rows and compare aggregate deltas against a live baseline.

The run also exposed teardown ordering around the deliberate non-cascading `UserKey.user_id` foreign key. The fixture now commits child `UserKey` deletion before loading/deleting the fixture users. This changes only test cleanup ordering; it does not weaken the production account-deletion FK contract.

This is useful release-QA evidence: realistic surrounding database data must not make an otherwise correct aggregate endpoint look wrong, and tests should prove both per-user correctness and aggregate semantics.


## 2026-10-07 — Admin Study Hub browser rerun: navigation path is now the blocker

The corrected admin Study Hub browser gate was rerun from a disposable Docker QA container. It produced **1 passed, 4 failed** after 240.41 seconds. The four failures all timed out in Playwright at `page.goto("http://app:5000/", wait_until="commit")` immediately after a successful `POST /login`.

This is materially different from the earlier test-isolation failures. The corrected fixture cleanup/baseline logic has not yet been exercised by those four cases because browser navigation never commits. Source inspection shows `/` is a Flask route serving the built frontend `index.html`; the next step is to isolate that HTTP document response and determine why Chromium inside the temporary QA container cannot receive the document. No Study Time production logic should be changed merely to make this test pass.

Release evidence remains **IN PROGRESS** for the admin Study Hub visibility gate. The offline content/artifact gate and the other release gates listed in `actualtest.md` remain separate and must continue according to the repository tracker.


## 2026-10-08 — Offline content gate: separate test-fixture defects from product defects

The offline generated-material browser gate has now exposed two different harness inconsistencies before reaching its product assertions.

First, the fixture initially ran database setup with host Python, causing a connection attempt to `127.0.0.1:5432`. Existing browser gates already showed the intended pattern: Playwright runs on the host against `http://localhost:5000`, while database fixtures run through `docker compose exec -T app python -`. That fixture was corrected on main.

Second, the fixture seeded the shared `prepza-offline-v2` IndexedDB database through three concurrent version-3 openers, each creating a different object store. This did not match the production v4 schema lifecycle and produced `NotFoundError` when one transaction requested a store another opener had not created. The fixture is now corrected to open v4 once, create `savedStudyHub`, `generatedMaterials`, and `generatedAudio` together, then seed them sequentially.

Neither of these two failures is evidence that the production app is broken. They are QA-harness failures. However, the earlier discovery that production v3 offline modules could create only part of the shared schema was a genuine product persistence defect and was fixed by the v4 IndexedDB migration. The browser gate remains necessary because code-level schema correctness is not the same as proving an existing v3 browser database upgrades and the full document/artifact/podcast flow works after reload and offline transition.

    
## 2026-10-08 — Offline content gate: second-stage navigation timeout

The fixture corrections allowed the browser gate to reach its first real product-level check:

    PASS: multiple saved documents remain listed offline

The next step failed with:

    Locator.wait_for: Timeout 15000ms exceeded
    waiting for get_by_role("button", name="Continue Reading", exact=True) to be visible

I traced this against the current production flow before changing application code. The My Study document entries are real button controls whose click handler sets activeDocumentId and opens document-study. The DocumentStudyHubScreen then loads the saved offline package and renders the real Continue Reading button; the native DocumentReaderScreen is the component that subsequently proves the Blob-backed reader with OFFLINE / Offline study copy.

Because the test timed out before those reader assertions, this run does not prove a production offline-reader failure. The browser test was too opaque about which UI state it had reached. The test has now been corrected to click the actual document-row button and dump the rendered page body when Continue Reading is still absent.

**Production-impact classification:** currently unclassified / not proven. Do not change production navigation or offline persistence based on this timeout alone. The next run must identify the actual rendered state first.

## 2026-10-08 — Offline content gate: final navigation-layer diagnosis

The newest failure was:

    waiting for locator("button").filter(has_text="Offline Economics Notes").first

This is not an offline-cache or generation failure. The test had already proved that all three saved documents remained listed offline. The failure occurred because the offline reader Back button returns to the document Study Hub, not directly to the parent Study Materials list.

The corrected test now follows the actual production navigation hierarchy: reader -> document Study Hub -> My Study -> document list.

The generated-material objective remains unchanged: artifacts are seeded as already-ready local records, the browser is taken offline, and the existing material replay screens must resolve those cached payloads without sending any generation POST request. This gate is about offline persistence/replay, not offline generation.


## 2026-10-10 — Offline content gate: worker startup race and offline replay logic audited

The user rebuilt and ran the content/artifact browser gate at commit `4f1ed663`. It stopped at:

    FAIL: Page.evaluate: Execution context was destroyed, most likely because of a navigation

The failing evaluate is the asynchronous IndexedDB fixture seed; the test did not reach its material replay assertions. This is recorded as **blocked before product assertions**, not as a feature failure.

I compared the exception with the actual service-worker implementation. The worker calls `skipWaiting()` on install and `clients.claim()` during activation; the registration script responds to `controllerchange` with `window.location.reload()`. The test had an arbitrary 1.2-second delay after `page.goto`, so fixture seeding could overlap that full document reload. The gate now records navigation events and requires the source-described same-origin startup reload plus service-worker control before running the seed. It also waits for document rows instead of reading the page immediately after the tabs render.

That source review exposed a separate real app defect: the four standard material screens requested `/me` before calling `generationRequest()`. Offline `/me` failure prevented the cached-material branch from being reached. The offline selection matcher also treated UI type `summary` as different from route feature `summarize`; the offline response was keyed as `summarize`, while SummaryScreen reads `summary`. The current main changes normalize these aliases, replay the exact selected ready artifact without auth/network lookup, and prohibit a generation POST fallback while offline. I also adjusted the Mind Map fixture to seed a string branch because the current renderer expects `branches: string[]`, not `{label: ...}` objects.

No release PASS is claimed: these source/test changes need a rebuilt local browser run. Required evidence remains successful replay of Summary, Flashcards, Practice Questions, Mind Map and Podcast after offline transition and reload, with zero generation POSTs.


## 2026-10-10 — Make offline artifact QA exercise the cache the app actually writes

The browser gate kept failing before its artifact assertions, so I stopped trying new locators and compared the actual runtime contract end to end.

### Evidence from source

- The backend exact-ready-material route returns the canonical stored record: `material_id`, `type`, `status`, `parameters`, and `payload`.
- The standard generation endpoints return screen-oriented responses such as `summary`, `flashcards`, `quiz`, or `mind_map`. Saving those response objects under the canonical `/materials/<id>` offline path was a shape mismatch.
- `GET /documents/<id>` exposes the artifact scope and owner. That gives the client a verified boundary: only a ready `private` artifact whose `owner_user_id` equals the signed-in account is saved by this path.
- A podcast's ready audio descriptor and binary media are separate. The player must persist both if it is to replay that podcast without revisiting the document screen while online.
- The service worker's `controllerchange` handler reloads the page. That explains why a long async IndexedDB seeding operation can be interrupted unless browser startup has actually settled.

### What changed

1. The app now saves the canonical exact-material response after confirming owner/scope/status; online generation reuse no longer caches the wrong UI response shape. The async-generation resolve path uses the same verification.
2. When a selected private podcast has ready audio, the app also persists the ready audio descriptor and fetched audio Blob, without blocking playback.
3. The gate creates existing ready private material rows in PostgreSQL and writes only source-document metadata/bytes into IndexedDB. It then opens materials through the actual UI while online, so the app—not the fixture—must populate `generatedMaterials` and `generatedAudio`.
4. The test's request guard allows online material POSTs through only when they carry the exact selected `X-Prepza-Material-ID`. Requests without that header are returned as HTTP 412 by the browser harness before Flask can enqueue a fresh generation job.
5. Podcast HTTP responses are stubbed at the browser boundary to return ready metadata and a tiny WAV. No AI API key, AI provider, or GPU is needed for this regression.
6. The test then goes offline, opens the cached artifacts, reloads, and reopens them. Offline generation POSTs remain forbidden. The test still checks source limits separately from browser-specific storage quota.

### What is and is not proven

The latest source commits and their GitHub Python-syntax check are not equivalent to a browser pass. The user has not yet run this latest guard-and-cache version locally. The gate remains **NOT TESTED** until the test completes the online cache, offline replay, zero-generation-POST, and offline reload assertions.

### What I learned

A cache test must distinguish the API response used by a screen from the canonical persisted object. It must also prove the cache writer runs; directly seeding the final material-cache rows can make the UI assertion green while bypassing the very code whose correctness we need to test.


## 2026-10-10 — Make the offline startup failure explain itself

The latest browser run still stopped before the artifact checks. The test reported two navigations to the same homepage, but its `login()` helper caught the underlying exception and raised a new `RuntimeError` that included only the navigation list. The outer test runner then printed only the exception message, so the cause of the failed wait or browser state check was hidden from the user-facing output.

I updated `scripts/test_browser_study_hub_offline_content.py` in commit `12e5a901` to include the original exception's type and message plus the current page URL. This is diagnostic instrumentation only: I deliberately did not add a sleep, increase the timeout, bypass service-worker control, or mark the gate green.

**Lesson:** exception chaining preserves the cause for a traceback, but a test harness that catches the exception and prints only `str(exc)` can hide that cause. Diagnostic context should be surfaced explicitly at the point where the harness converts the exception.

**Next step:** rebuild the current image, rerun the focused browser test, and use the new `underlying=...` output to choose the smallest evidence-based fix. The gate remains **NOT TESTED** until the complete online-cache → offline replay → zero-generation-POST → reload assertions pass.


## 2026-10-10 — Separate service-worker support from control

The browser failure now says `supported: true`, `controlled: false`. That is not enough to blame an outside dependency: API support is present, but registration and lifecycle are still unknown. In particular, two same-URL navigations do not prove that the second page is controlled.

The follow-up diagnostic commit `8022890ef729824b8156c5f26dfca9375c3d6f03` adds the current registration scope and worker states, checks the HTTP response/content type for `/sw-register.js` and `/sw.js`, and records relevant console and request failures. Use that output to choose the smallest root-cause fix; do not add sleep-only workarounds, suppress the assertion, or mark the offline gate passed.


## 2026-10-10 — Inspect Chromium worker lifecycle, not just page console

The latest browser probe receives HTTP 200 for both worker scripts and sees a root-scope registration, but all three registration worker slots (`installing`, `waiting`, `active`) are null, with no controller. This is consistent with a worker that failed before becoming active, but the evidence does not prove the exact cause. Page console alone can miss errors raised in the worker execution target.

Commit `3f28284f2cffb3e67c07923284decf43e75f1687` adds Chrome DevTools Protocol event capture for `ServiceWorker.workerErrorReported`, registration updates, and version/lifecycle updates before page navigation. Read that evidence before changing production code. Keep the test assertion strict and the offline release gate blocked until the actual lifecycle failure is resolved.


## 2026-10-10 — Local shell fetches are part of worker installation

Prepza's service worker waits for `precacheShell()` in its install event; that function fetches `/offline.html`, `/manifest.json`, `/icon-192.png`, and `/icon-512.png`. Chromium reports the worker still `installing` with no worker error, so these requests are the next bounded check. This narrows the diagnostic target without assuming that an asset or cache operation is the cause.

Commit `36a22b29c4860ec103b40d00ae6da761396dc3a2` records HTTP status, content type, byte count and elapsed time for those local resources. If all are prompt and successful, do not keep adding waits; move on to instrumenting the installation/cache step itself.


## 2026-10-10 — Watch the service worker's own requests

The latest six page-level probes for `/sw-register.js`, `/sw.js`, `/offline.html`, `/manifest.json`, `/icon-192.png`, and `/icon-512.png` all returned HTTP 200 in under one second. That rules against a simple missing/slow asset explanation for those page fetches, but not against the worker's install code or CacheStorage operations: the page's probe requests are not the same requests initiated by `precacheShell()`.

Commit `fdbb2aa66c4b910654ccd2aaed785c9f17fe0b86` records Playwright service-worker console/close events and worker-owned shell requests at request/response/completion/failure. Use that timeline to identify whether installation is awaiting worker fetches or failing after completion. No production behavior or pass criteria were changed.


## 2026-10-10 — Do not use navigation count as a service-worker readiness signal

The repeated output showed all worker-owned precache requests finishing, but each diagnostic reported `controlled` and registration state sampled before the asynchronous asset probes finished. Two main-frame navigations are not a reliable substitute for the actual control condition. That meant we were collecting more evidence without waiting on the property the test ultimately needs.

Commit `b212a9193702ad4446bc1f45143ca11bbc900c9a` now polls for a complete root document whose `navigator.serviceWorker.controller` is present, and makes the failure snapshot after the probes. If it still times out with no active worker, that will be much stronger evidence of a real lifecycle failure. Do not mark the offline gate passed until the full end-to-end test succeeds.


## 2026-10-10 — Separate missing API materials from missing rendered cards

The test has progressed beyond service-worker startup and now times out on the first Summary card. Before changing the UI or weakening its locator, verify the authenticated `GET /documents` response for the fixture user's three documents and their five expected ready types. The UI reads this bulk endpoint and maps each item's `id`, `type`, `status`, and `parameters` into buttons titled with the source document.

Commit `920e80ebb515321014cba3b886904a6bb9dc8668` adds that API contract check and reports visible buttons/page text if the API is correct but the card is absent. Use those results to make the smallest evidenced correction; do not assume another service-worker failure or change production behavior speculatively.


## 2026-10-10 — Concurrent online and IndexedDB loads must merge

The API assertion and visible empty state gave the important clue: the server returned all expected materials while the component displayed none. In `StudyMaterialsScreen`, online `/documents` data and `loadOffline()`'s IndexedDB result write to the same state concurrently. An empty cache lookup can finish after the online request and erase its rows.

Commit `45965bfeeebdf804a122a432621a17455b2d7589` replaces both state overwrites with a deduplicating merge keyed by document ID and material ID. The browser regression needs a rebuilt app image before verification. Treat this as an identified and patched race, not yet a verified release pass.


## 2026-10-10 — Keep My Study source documents local-first

The user clarified the intended boundary: upload already writes the original document Blob and metadata into the student's local Study Hub package; Library remains the remote/browsing surface. I therefore changed only the My Study path, not the Library implementation.

When opening a document with a valid IndexedDB package for the current locally remembered account, `DocumentStudyHubScreen` now uses saved metadata, cached material summaries, and local reading position before considering any network request. Documents without a usable local package retain the prior online fallback, so Library-originated items were not intentionally broken. I also removed the duplicate `/me` lookup from the local-listing routine; the separate `/me` request for Library action CSRF remains.

Selected ready materials now use a local-first replay contract. If cached, they open directly from IndexedDB whether the browser is online or offline. If not cached and online, the screen reads the exact canonical material record by GET, then saves it only after the existing server detail check confirms it is a private artifact owned by the active student. It does not POST to an AI generation endpoint to reopen a ready artifact. Shared artifacts are not copied into the private offline cache.

The focused browser gate was changed to make that contract measurable: the initial cache-fill stage expects canonical GETs and rejects generation POSTs; offline replay still runs with the browser disconnected and records any unexpected POST. The preceding local run failed before this patch, so there is no passing browser result yet. Rebuild and run `python scripts/test_browser_study_hub_offline_content.py -q` before declaring the fix verified.

## 2026-10-10 — The PDF reader must prefer the upload-time local copy

A follow-up inspection found the PDF reader still called document-detail, reading-progress, and rendered-page endpoints first whenever the browser had connectivity. That contradicted the local-first requirement even though the Study Hub screen itself could read its IndexedDB metadata.

The reader now tries the current user's verified IndexedDB Blob first whether online or offline. Its old server fallback remains for records without a complete local package; this preserves the existing route for content that is not available locally. The separate background `/me` request remains for authenticated reader actions, while the document bytes/rendering come from the local Blob. No Library implementation was changed.

The browser lifecycle regression now seeds a real one-page PDF (rather than a placeholder text Blob), intercepts source-document detail/reading/page GETs before My Study navigation, and requires the online reader to reach the PDF's parsed one-page canvas with the offline-copy indicator. It fails on any attempted source-document GET. This provides a concrete regression check for the behavior the user requested.

**Not yet browser-verified:** the last reported local failure occurred before this reader fix. Run both `python scripts/test_browser_study_hub_offline.py -q` and `python scripts/test_browser_study_hub_offline_content.py -q` after rebuilding the app image. Static CI success is not a substitute for these real-browser gates.

**CI status update (2026-10-10):** GitHub's Python syntax, frontend build, screen loading, student contract/frontend, security regression, and standard test checks were green for the same code/test state. This validates syntax/build and existing automated contracts, not that the local browser rendered the IndexedDB PDF and replayed all materials; those real-browser checks remain pending.

## 2026-10-10 — Make private cache eligibility part of the canonical response

A canonical ready-material GET now includes `private_to_current_user`, computed by Flask from the authenticated user, the source document owner, and the artifact's privacy scope. This lets the frontend cache that exact canonical row without first asking for the whole document detail and then fetching the artifact separately. The helper also checks that the row's material type matches the type being opened, so a malformed selection cannot be cached under the wrong expectation.

The flag is false for shared/Library artifacts. The app may still open a shared material when the existing route authorizes it, but this cache helper will not copy it into the student's private offline material store. No Library frontend or publication code was changed.

The browser contract now verifies that the initial online material cache-fill made canonical GETs (not generation POSTs), all responses returned HTTP 200 and explicitly confirmed private ownership for the fixture student, and opening a saved My Study document did not request its document detail or reading state again. Actual local PDF parsing/rendering remains covered by the separate `test_browser_study_hub_offline.py` gate.

GitHub CI had passed frontend build and the listed contract checks on commit `125dbe31234692c65a187c1556efb3811cad4725`. The additional expected-type guard is on the newer commit `628a8e031e492b8b7b4200a38303ee36e3250ceb`, whose CI is still running at the time of this note. No local browser result has yet been supplied after these changes.


## 2026-10-10 — Preserve account isolation while removing duplicate identity requests

Do not replace session validation with only the last local account ID. My Study now shares one `/me` promise: it refreshes the remembered user ID when connected and sets the Library-action CSRF token from the same response. When disconnected, it safely falls back to the existing local ID for offline-only access. That keeps the reduced request count without letting a prior browser account ID become the only account check.

The offline material cache helper also validates the canonical artifact's type against the exact selected feature before saving. Both protections are included in commit `62da5f40301230fa9919013e770fad41c9631308`. Current CI had passed Release QA Trace and Admin Route Contract; frontend build steps (including typecheck/build) had passed while the job was completing cleanup, with several other workflows still running. Real browser verification still requires both documented local tests after rebuilding Docker.


**CI completion update:** All listed GitHub automation runs completed successfully on code commit `62da5f40301230fa9919013e770fad41c9631308`, including frontend typecheck/build, Screen Loading Audit and student/admin/economics/realtime/security contracts. The earlier in-progress status above is now closed. The complete local browser assertions have not been executed by GitHub or verified in the user's Docker runtime, so the release gate remains pending.


## 2026-10-10 — A ready Summary card must restore its existing artifact

The real-browser offline-content gate was run locally at commit `f0b848274311a982e277428ef5751936ef8f590b`. The fixture/API contract passed: `GET /documents` returned all three test documents and all five ready material types. The run then failed waiting for `Offline summary` after the first Summary card was clicked. The test exited `1` before offline replay, reload, podcast audio, or zero-generation-POST assertions ran.

The useful distinction is that the API has the ready material row, but that alone does not prove the UI can open it. In the inspected frontend, `StudyMaterialsScreen.openMaterial` saves the chosen `{ documentId, materialId, type }` to `sessionStorage` as `prepza-open-material` and routes to the feature screen. `SummaryGenerationScreen` initializes in `config` and loads identity/document/usage, but does not consume that selection to restore the existing payload. That mismatch is the leading root-cause hypothesis and must be fixed at the ready-material replay boundary, not by relaxing the browser assertion or starting new AI generation.

The local checkout was behind the GitHub/Graphify code head and had uncommitted `docker-compose.vps.yml` changes plus an untracked `hello world` file. Preserve both; do not use `git reset --hard` to sync. First capture the current diff and identify the untracked file, then safely stash or commit only intentional local changes before updating the checkout. Rebuild the app image from the exact target commit before repeating browser tests.

**Learning:** a green bulk API assertion proves fixture visibility, not the user journey. A ready-artifact gate must prove the selected artifact's ID/type flows from the Study Materials card into the generation screen, that the canonical GET/cache path returns the right payload, and that the UI renders it without an AI-generation POST. Latest-main browser status remains unverified until rerun.

## 2026-10-18 — Mind Map replay was being erased by the prebuild transformer

### What the browser showed

The rebuilt app on `400a6ce` passed the local-first source-document check and showed all fixture materials in `GET /documents`. Summary, Flashcards and Practice Questions opened their existing ready payloads. Mind Map stayed on its configuration screen and never made its expected canonical material GET; the browser test saw no generation POSTs.

### Root cause

The source component was not the only source of truth. During `pnpm prebuild`, `tools/apply_generation_ui_build.py` wires the newer generation screen components into `App.tsx`; its call to `tools/apply_study_generation_polish.py` rewrites the body of `MindMapGenerationScreen`. The replacement template had the `/me` and document-title effect plus the generation handler, but did not preserve the effect that reads `prepza-open-material`, fetches the exact ready material and restores it to the map. Therefore a patch to the component source alone was not enough: the build deleted that behavior before Vite built the frontend.

### What changed in source

- Commit `ea149abe` adds the selected ready-material replay effect to the replacement template, including validation, cancellation on unmount, and error display.
- Commit `ce7a0afd` adds a regression test that copies the transformer and screen into an isolated temporary repository, executes the actual transformer, and verifies the replay effect survives its rewrite.
- The release tracker now keeps the replay gate and the final deep technical study/architecture diagram explicitly unfinished.

### Verification boundary

The new focused test and a fresh browser run against the post-fix build have **not yet been executed** in the user's local checkout. The earlier run is evidence for the pre-fix failure only. Do not report Mind Map replay as fixed until the focused contract tests and the full post-fix browser gate pass.

### Engineering lesson

When the frontend build runs source-transforming scripts, the transform template is production source too. A durable regression test should run the transformer, not merely search the pre-transform component file for the desired code.

## 2026-10-18 — CI failures without job logs are not a passing gate or a diagnosed code defect

The latest observed main commit had 11 GitHub Actions workflow runs, all reporting failure within about three seconds. The job metadata exposed no steps or log URL, and the log-download API returned `BlobNotFound`. This means two conclusions are both important:

- CI cannot be called green; the release gate is unresolved.
- The underlying code failure cannot be diagnosed from this response alone. Do not change application code speculatively just to address an absent log.

Next: obtain actionable job output or rerun after checking the runner/log path, while separately running the focused local generation contract and post-fix browser regression. Release remains blocked.

## 2026-10-18 — Follow-up failure is a click hit-test issue, not the first replay bug

The newly rebuilt app rendered the ready Mind Map payload for Offline Economics Notes. That is the expected behavior after adding the selected-ready-material effect to `tools/apply_study_generation_polish.py`'s replacement template.

The run later stopped on the Mind Map card for Offline Statistics Notes. Playwright found the button and reported it was visible and stable, but another `<div>` intercepted the click. Because the exact interceptor was not named by the original failure output, the safe response is to add DOM hit-test diagnostics and rerun, not use `force=True` or guess at CSS.

The new browser test commit `6355db53` adds an additive diagnostic with the hit point, top element and `elementsFromPoint` stack. This should identify whether the blocker is a fixed overlay, the app navigation, or another positioned element.

### Running source-only tests on Windows
The first focused pytest command did not run assertions because importing the Flask app during collection triggered database startup against the Compose-only hostname `postgres`. Moving `from app import app` into the backend-route test (commit `d4dd452c`) isolates source-only tests. Use `python -m pytest -q tests/test_frontend_ai_generation_contract.py -k mind_map_replay`; do not claim it passed before seeing output.

### Avoiding duplicate source authority
The immediate replay correction was applied to the component replacement template because that template owns the built implementation. The raw `.tsx` component and the template still duplicate an entire screen implementation, however. After resolving the click blocker and restoring the full browser gate, carefully consolidate the intended implementation into one canonical source and make the build script validate or patch narrowly. Retain a transform-level regression test; build output must not erase application behavior.

## 2026-10-18 — Podcast replay fix queued for runtime verification

The latest browser run confirmed the My Study layout fix and all 12 summary/flashcards/quiz/mind-map replays, with canonical private-material GETs and no generation POSTs. Podcast replay exposed a second issue: the active generated screen came from `PodcastGenerationScreen` in `frontend/src/generation/GenerationScreens.tsx`, not the legacy player in `App.tsx`. It fetched audio without the selected `material_id`, producing the fixture URL `/offline-fixture-audio/0`; its visible `>` button had no accessible name.

Current `main` fixes exact ready-podcast selection, binds all audio status/start/retry/recovery paths to the selected material ID, adds accessible Play/Pause labels, updates audio caching for query-bearing paths, and allows cached replay without an online usage refresh. The test now checks the exact audio URL, cached script/descriptor/Blob, and Blob-backed offline replay after reload.

**Status: not yet runtime-verified.** Pull current `main`, run the focused `podcast_replay` contract test, rebuild the Docker app, and run the complete `scripts/test_browser_study_hub_offline_content.py -q` gate. Do not mark the gate PASS before offline podcast replay and reload assertions pass.

## 2026-10-19 — Current-main frontend, realtime and E2EE checks are green

The current-main commit `6bd7881c6c778ae93ed6460243e9ee2cf656f86c` fixes the BottomNav Create CTA JSX parse/type error by grouping its two children in a fragment. Before the fix, the Frontend Build failed TypeScript with TS2657 at `frontend/src/App.tsx(1298,15)`, and Screen Loading Audit stopped while generating production source at the same JSX block.

After the direct-to-main fix, the following GitHub Actions runs completed successfully on that exact commit:

- Frontend Build (TypeScript typecheck, service-worker validation, production build)
- Screen Loading Audit
- Realtime Runtime Regression
- E2EE Security Regression
- E2EE Chat Validation
- Student Frontend Contract and Student Contract validation
- Chat UX Contract, Admin Route Contract, B2B contract validation, AI economics validation, Kokoro GPU worker validation, Release QA Trace

This closes the specific current-main CI/JSX/realtime/E2EE failures. It does **not** prove all release gates are complete. The Study Hub offline artifact/podcast browser gate is still IN_PROGRESS because its latest documented run predates the fixes and needs a rebuild plus full browser execution. Mobile responsive visual checks, cross-system journeys, representative existing-database upgrade rehearsal, clean full regression, and real external-provider checks also remain open. The 400-user load test stays deferred until functional, browser, recovery and CI gates are green.

No production deployment was performed. No external payment, email, AI or storage provider was contacted as part of these CI checks.


## 2026-10-26 — Offline artifact regression and responsive release evidence

### What changed in the evidence

The latest tested code commit is `6c88a908c5088d23f869d6a564b9ff1c90b8caed`. GitHub Actions [Release Browser and Cross-System Regression run 41](https://github.com/apexstudying-cmd/prepza/actions/runs/40324221821) passed. The successful release job built the production app image, started isolated PostgreSQL/Redis services, applied Alembic migrations, ran the full disposable PostgreSQL QA suite, passed mobile/tablet responsive browser checks, passed online/offline and generated-artifact browser journeys, and uploaded responsive screenshots.

Related current-commit checks also passed: [Frontend Build](https://github.com/apexstudying-cmd/prepza/actions/runs/40324221443), [E2EE Security Regression](https://github.com/apexstudying-cmd/prepza/actions/runs/40324221387), [Realtime Runtime Regression](https://github.com/apexstudying-cmd/prepza/actions/runs/40324221275), and [Screen Loading Audit](https://github.com/apexstudying-cmd/prepza/actions/runs/40324221236).

### What this proves—and what it does not

- It provides current-main CI evidence for the Study Hub offline/generated-artifact journey and the mobile/tablet responsive checks.
- It exercises the application in an isolated container/database environment rather than relying on the laptop's possibly stale Docker image.
- It does **not** prove every device/browser combination, test live payment or email delivery, validate every real provider credential, or establish production readiness.
- Release remains blocked until the existing-database upgrade rehearsal, controlled provider checks, remaining recovery checks, final clean regression, and source-grounded architecture/documentation audit are completed.
- No production deployment was performed; the 400-user load test remains deferred.

### Next gate

Prioritize a representative existing-database migration rehearsal. A fresh database bootstrap is already exercised by CI but is not a substitute for upgrading a populated prior-version schema and checking its existing records and constraints.


## 2026-10-26 — Existing-database migration rehearsal passed

GitHub Actions [Existing Database Migration Rehearsal run 1](https://github.com/apexstudying-cmd/prepza/actions/runs/40327691259) passed on code commit `4584de061162a5dc010b03847d4d09a7aea81e1c`.

The workflow built the production app image, migrated disposable PostgreSQL to prior revision `20261005_chat_attach_source_doc`, seeded existing document-content and generated-material rows, then upgraded to `20261007_doc_material`. It verified that old record contents survived, legacy rows remained valid with NULL `material_id`, and the new foreign-key relationship accepted a valid material link.

A fresh bootstrap proves the schema can be created; a populated revision-to-revision rehearsal additionally checks upgrade preservation. The rehearsal used deterministic CI fixtures, not a production snapshot. Provider checks, remaining recovery testing, final regression and the full architecture/documentation audit still block release. No deployment was triggered.


## 2026-10-26 — Redis worker reconnect test found and fixed a real crash

The first run of [Redis Worker Reconnect Recovery](https://github.com/apexstudying-cmd/prepza/actions/runs/40328751982) failed for a useful reason. The test started the real `chat_event_worker.py`, restarted Redis while it was consuming messages, and caught the process exiting with `redis.ConnectionError`.

### Root cause

The queue loop already caught timeout/connection errors around `XREADGROUP`, but called `_claim_stale_messages()` before that guarded block. If Redis restarted at that exact point, `XAUTOCLAIM` raised `ConnectionError` and crashed the worker before the existing retry behavior could run.

### Fix and proof

We changed `chat_event_queue.py` to treat transient Redis timeout/connection errors during stale-message reclaim as recoverable. The regression now restarts disposable Redis during a live worker, then verifies a post-restart event is published to the correct conversation and acknowledged.

[Redis Worker Reconnect Recovery run 3](https://github.com/apexstudying-cmd/prepza/actions/runs/40329059178) passed on code commit `9d041e5c60a2bff2ea6379acae61d51e780afd65`. The same commit's Realtime Runtime Regression, Frontend Build, Screen Loading Audit, E2EE Security Regression, Release QA Trace and related contract checks also passed.

### What remains

This closes only the exercised worker/Redis reconnect path. Controlled provider tests (Paystack, SES, OpenAI, R2 and the GPU/audio provider), webhook retry/idempotency, restore plus application smoke tests, final clean regression and the source-grounded architecture/documentation audit remain outstanding. Release stays blocked and deployment remains prohibited.


## 24. Restored PostgreSQL application smoke test — 2026-10-26

The [PostgreSQL Backup Restore Rehearsal run 8](https://github.com/apexstudying-cmd/prepza/actions/runs/40329949883) passed on commit `69cc6e6a65edc2897ebc5e99dac57f963e8f5d75`. Both jobs passed: the existing-database upgrade/data-preservation rehearsal and the custom-format backup/restore rehearsal. The restore job restored a PostgreSQL 17 custom-format dump into a new disposable database, checked matching Alembic state, public-table count and sentinel data, then configured Flask against the restored database and passed the SQLAlchemy sentinel read plus `/health` and database-backed `/universities` requests. The restore database was removed after the run.

This closes the specific CI gate for a basic application smoke test against restored data. It does not prove a real production backup, external provider behavior, or end-to-end recovery of provider/webhook queues. Release remains BLOCKED. The latest commit includes verification/workflow changes; prior runtime/browser evidence remains associated with its exact recorded commit, not retroactively attributed to this SHA.


## 2026-10-26 — B2B monetization gate remains open

See `docs/qa/B2B_MONETIZATION_AUDIT_2026-10-26.md`. The current B2B contract workflow passing is evidence for its implemented checks, not the whole advertising product. Open gaps include viewability qualification, stable retry keys, raw-versus-unique clicks, server-side debounce/abuse handling, campus attribution, CTR/CSV campaign reports, and end-to-end conversion evidence. `qa/release_status.json` tracks `b2b_monetization_integrity` as IN_PROGRESS. Keep release BLOCKED until the end-to-end gate passes; do not invoice performance metrics that have not been verified.


### B2B event IDs — follow-up verification

The backend impression/click endpoints now reject missing/malformed event UUIDs instead of generating a random event key per request. B2B contract workflow [40350611960](https://github.com/apexstudying-cmd/prepza/actions/runs/40350611960) passed on code commit `df1552801186bdb4f01821afb5d9569fe838238f`; the test-only commit failed before the implementation as expected. Frontend UUID reuse and full browser-to-ledger retry proof remain open, so the overall `b2b_monetization_integrity` gate stays IN_PROGRESS.


### B2B viewability code follow-up — 2026-10-26

The sponsored opportunity card now requires >=50% visibility for 1.5 continuous seconds and resets the timer when offscreen or the document is hidden; a click no longer forces an impression, and the click route receives a stable UUID. Backend impression/click endpoints require valid UUIDs. B2B contract workflow [40351270116](https://github.com/apexstudying-cmd/prepza/actions/runs/40351270116) and Frontend Build [40351270131](https://github.com/apexstudying-cmd/prepza/actions/runs/40351270131) passed on runtime code commit `b79bd0197c2b4dca786e5d9a22c687837105e625`. Browser-to-ledger viewability/retry tests remain outstanding, so the B2B monetization gate stays IN_PROGRESS.

## 2026-10-27 — B2B raw-click regression and browser-to-ledger gate passed

The raw-click reporting fix landed in code commit `74f0f0380d731223ea791054350e3ba4abbc9fb6`. GitHub Actions [run 40498397254](https://github.com/apexstudying-cmd/prepza/actions/runs/40498397254) passed the B2B browser-to-ledger journey, the full disposable PostgreSQL QA suite, mobile/tablet responsive checks and online/offline generated-artifact browser journeys. The previously failing campus aggregate assertion now passes with 10 reached accounts and 10 raw clicks; reporting counts distinct interaction IDs across `click_raw` and `click` event variants so duplicate retries do not inflate raw interactions.

The B2B gate remains IN_PROGRESS, not PASS: the exercised browser/ledger path is green, but independent anti-tamper viewability qualification and server-side abuse/debounce policy still need review, and CPA/fixed-placement billing is not implied. Release tracker evidence was updated in commit `8982bfeb57b7af1dda9e35822eb33857d434b8b7`; overall release remains BLOCKED. External provider verification remains NOT_TESTED until safe provider-side staging evidence exists. No live payment or billable GPU job was triggered.


## 2026-10-27 — refund webhook idempotency review (pending CI)

Code review identified a duplicate `refund.processed` webhook risk: the ledger entry was deduplicated, but the payment's cumulative refunded amount could still be incremented on replay. Added a real-route regression to the disposable PostgreSQL checkout scenario (commit `655e01b8f001ac54929d334950327ce2d759c3c9`) and changed the handler to persist processed refund identities and acknowledge duplicate events without mutating totals (commit `3e26d22bf9ceaeadbc98e5f82311b6af02691109`). The CI run for this new test is not yet confirmed. Do not mark recovery/idempotency PASS until it passes; release stays BLOCKED, with no live payment activity.


## 2026-10-27 — recovery gate evidence

The completed recovery steps in [run 40502457332](https://github.com/apexstudying-cmd/prepza/actions/runs/40502457332), runtime commit `e1d9ef42b533c9fb3fb14de2a4a3d66e30714015`, passed: full disposable PostgreSQL QA, the student Paystack invalid-signature/retry/duplicate-entitlement regression, B2B duplicate and distinct-refund idempotency cases, and the B2B browser-to-ledger debounce test. The initial browser attempt had exposed an outdated raw-click-count expectation; the test was corrected to count the additional raw-only interaction, and the rerun passed the B2B browser step. Overall browser workflow still awaited online/offline artifact verification; do not infer the whole run passed until its final conclusion is available. Provider-side checks and independent server-side viewability qualification remain open.


## 2026-10-27 — final browser/disposable PostgreSQL workflow passed

[Run 40502457332](https://github.com/apexstudying-cmd/prepza/actions/runs/40502457332) finished successfully on runtime commit `e1d9ef42b533c9fb3fb14de2a4a3d66e30714015`. Responsive mobile/tablet, B2B browser-to-ledger, full disposable PostgreSQL QA, and online/offline generated-artifact browser journeys all passed. The same run validates the corrected raw-click reporting expectation after adding a server-side debounce test, plus refund replay/idempotency coverage. The release tracker now records payment recovery as PASS. B2B monetization remains IN_PROGRESS because viewport visibility qualification is client-side; external-provider verification remains NOT_TESTED because safe staging/provider evidence is still needed. The dedicated final clean full regression and documentation audit remain open; release stays BLOCKED.


## 2026-10-27 — QA trace manifest expanded and reverified

Extended `qa/release_manifest.json` to trace B2B sponsored metering, payment recovery/idempotency and external-provider boundaries; marked Shared Streak as intentionally outside launch scope; refreshed E2EE and personal-streak notes to match the release tracker. The first trace run [40503850645](https://github.com/apexstudying-cmd/prepza/actions/runs/40503850645) caught two invalid source anchors for delivery ledger names in `b2b_campaign_metering.py`. Replaced them with real module anchors (`EVENT_TYPES`, `record_billable_event`, `campaign_target_matches_student`); corrected trace run [40503963385](https://github.com/apexstudying-cmd/prepza/actions/runs/40503963385) passed. This is structural trace evidence, not a replacement for provider-side testing. Release remains BLOCKED.


## 2026-10-31 — local Supabase-to-PostgreSQL migration rehearsal

The pre-change local backup was restored successfully into disposable database `prepza_migration_test_20261031` (112 public tables). The clone's Alembic revision and five relevant table states matched the working local database: revision `20261007_doc_material`; Shop tables absent; both shared-streak tables present.

A stale running app container contained migration files only through `20261007_doc_material`. A one-off container from the rebuilt app image contained the four newer migrations and reported `20261030_shared_study_streak` as its Alembic head. The one-off container ran `alembic upgrade head` with `DATABASE_URL` redirected to the disposable clone and returned successfully.

**Verification remains pending:** query the clone's `alembic_version`, Shop/streak tables, columns, indexes, constraints, foreign keys and preserved sentinel/data counts. Do not mark migration PASS based only on the process exit. No migration was run against working local `prepza` or live Supabase; no Supabase data has yet been imported. See `docs/engineering/LOCAL_SUPABASE_DATA_MIGRATION_WALKTHROUGH.md` for exact commands and learning notes.

## 2026-10-31 — disposable Alembic migration database-side verification

After the one-off container ran `alembic upgrade head` against `prepza_migration_test_20261031`, direct PostgreSQL queries confirmed Alembic revision `20261030_shared_study_streak` and existence of `shop_listing`, `shop_saved_listing`, `shop_report`, `study_friend_streak`, and `study_friend_streak_activity`. This is a **partial rehearsal PASS**. Column definitions, indexes, constraints, foreign keys and preservation of pre-existing records remain to be checked. The working local DB and Supabase have not been migrated.


## 2026-10-31 — Group Detail screen extraction (PR #62 merged)

The existing Group Detail screen was moved from `frontend/src/App.tsx` to `frontend/src/screens/groups/GroupDetailScreen.tsx`; group response types were moved to `frontend/src/types/groups.ts`. This is a structural move only. The full original 417-line screen body was compared byte-for-byte with the extracted body after normalizing only the component signature and explicit props. The screen still uses the same state, effects, API endpoint strings, CSRF headers, interaction handlers, and UI markup. Existing app-shell EmptyState/ErrorState components are injected as props rather than copied or redesigned. The group-detail route and active group ID wiring remain in the app shell.

Verification on PR code head `a342e822ca3a240257ecb5f8f84ad27d873985ac`: Frontend Build [41233691287](https://github.com/apexstudying-cmd/prepza/actions/runs/41233691287) passed including source-transform/module tests, TypeScript and production build. Release Browser/Cross-System Regression [41233691818](https://github.com/apexstudying-cmd/prepza/actions/runs/41233691818) passed production image, disposable DB/migrations/ledger, responsive checks, B2B browser-to-ledger, full PostgreSQL QA, and online/offline/generated-artifact browser journeys. Related student/admin/AI/B2B/E2EE/navigation/control API contract workflows passed. PR #62 was squash-merged as `adbd7a9fc5bac3487e67f6f3ea319a3845e7401b`. Post-merge Frontend Build and Release Browser/Cross-System Regression run [41234848528](https://github.com/apexstudying-cmd/prepza/actions/runs/41234848528) passed on the exact merge commit.


## 2026-10-31 — Social follow screens structural extraction (PR #64)

The existing `FollowListScreen` (followers/following modes) and `FollowRequestsScreen` are moved into `frontend/src/screens/social/FollowScreens.tsx`. The existing `FollowListUser`, `FollowRequestItem`, and `MessageRequestItem` TypeScript declarations are moved to `frontend/src/types/social.ts`; `MessageRequestItem` and `FollowRequestItem` remain imported by the existing Chats screen. The original screen component bodies are preserved; only the module boundary, narrowed navigation callback types, and injected shared EmptyState component prop are added. No API URLs, HTTP methods, CSRF headers, loading/error handling, optimistic follow state transitions, request accept/decline behavior, UI markup, or route IDs are intended to change. A focused contract test is included in Frontend Build CI. On application-code head `b51e7c4623423bee92234ea4ff9a2dc3482e35b2`, Frontend Build [41237822214](https://github.com/apexstudying-cmd/prepza/actions/runs/41237822214) and Release Browser/Cross-System Regression [41237822198](https://github.com/apexstudying-cmd/prepza/actions/runs/41237822198) passed. Frontend Build reported 35 source/module tests and 5 offline Library tests passing, TypeScript, service-worker validation, Vite production build, and launch/architecture audits. Release regression passed production image, disposable PostgreSQL/Redis, Alembic migrations and SQL ledger, responsive mobile/tablet browser checks, B2B browser-to-ledger regression, 98/98 disposable PostgreSQL QA tests, online/offline generated-artifact journeys, screenshot upload, and service cleanup. Admin Route Contract, Student Contract, Student Frontend Contract, AI Economics, AI Generation Architecture, B2B, E2EE Security, E2EE Chat, Study Navigation, and Prepza Control API workflows also passed. StudyHub Library Flow was skipped by its workflow conditions. PR #64 was squash-merged as `7b0e9301543beabc5dee02af2388983737bada5c`. Post-merge Frontend Build [41238821182](https://github.com/apexstudying-cmd/prepza/actions/runs/41238821182) and Release Browser/Cross-System Regression [41238821241](https://github.com/apexstudying-cmd/prepza/actions/runs/41238821241) passed on that exact merge commit.

## 2026-11-05 — Login screen extraction (PR #65)

The Login screen is now owned by `frontend/src/screens/auth/LoginScreen.tsx` rather than being declared inline in the main `App.tsx`. This is a structural boundary, not a login redesign. The source comparison in the PR reports that the original 86-line component body remains byte-for-byte identical after normalizing only the named/default export and narrowing the navigation callback's type to the three destinations actually used. The existing API endpoint strings, POST methods and payloads, Google OAuth redirect, local state, error/resend handling, labels, layout and navigation targets remain intact.

Why the narrower prop type is useful: the extracted module does not need to know every route in the app. It only needs to express the destinations this screen can request. The app shell remains responsible for the full route union and passes the existing callback. This reduces coupling without moving navigation ownership or changing runtime behavior.

Evidence:
- Frontend Build [run 41241016697](https://github.com/apexstudying-cmd/prepza/actions/runs/41241016697): source/module contracts, offline Library regression, functional wiring/schema audits, TypeScript, service worker and production build passed.
- Student Frontend Contract [run 41241016700](https://github.com/apexstudying-cmd/prepza/actions/runs/41241016700): Chat UI, Morio identity, StudyHub offline storage and student screen end-to-end contracts passed.
- Release Browser/Cross-System Regression [run 41241016614](https://github.com/apexstudying-cmd/prepza/actions/runs/41241016614): production image, disposable database/migrations/ledger, mobile/tablet responsive browser checks, B2B metering, full disposable PostgreSQL QA and online/offline generated-artifact journeys passed.
- StudyHub Library Flow was skipped by workflow conditions; no pass is claimed. Live third-party provider behavior is outside these CI checks.

Learning: moving a screen to a feature-owned module is safe only when the dependency contract is explicit and existing behavior is protected by tests. A successful build alone is not enough; this change was also checked against student-specific contracts and the broader browser/cross-system regression. The PR remained draft in the recorded snapshot, so this note records verification, not a merge.

### Post-merge status

PR #65 was subsequently marked ready and squash-merged to `main` as `222b4011c40ddadaae3bdcf331022b79a78f5926`. The documentation-complete PR head's Frontend Build, Student Frontend Contract, security and contract workflows passed; Release Browser/Cross-System Regression [run 42000088464](https://github.com/apexstudying-cmd/prepza/actions/runs/42000088464) also passed production image, disposable database/migration, responsive, B2B, PostgreSQL, online/offline and generated-artifact journeys. This is pre-merge-head CI evidence; it does not claim a separate post-merge workflow ran or that the wider refactor is complete.


## 2026-11-05 — authentication flow extraction (PR #66)

The five remaining auth-flow screens now live in frontend/src/screens/auth/AuthScreens.tsx; Login remains in its own LoginScreen.tsx. This completes the auth screen boundary without moving route IDs or changing the existing sign-up, OTP, password-reset, verification, referral, or session-storage behavior. Source comparison found the original component bodies unchanged apart from export signatures and narrowed navigation types.

The build pipeline had an implicit location dependency: tools/apply_unique_usernames.py expected Signup inside App.tsx. Rather than weakening or deleting the transform, it now recognizes the extracted module and retains the old inline fallback. Both modes and idempotence are covered by tests. PR #66 was merged as 29b582b6ca9e47b8a0cd725673c6be76b71358a1; Frontend Build, Student Frontend Contract, and full Release Browser/Cross-System Regression all passed on the exact PR head (runs 42001807537, 42001807515, and 42001807738).

## 2026-11-05 — Chat Options extraction (PR #67; verified and merged)

Chat Options is being extracted separately from the more sensitive E2EE message detail and realtime paths. The screen body remains unchanged except that the existing file-extension helper and image-extension list are explicit props, and shared data types now have a feature-owned module. CI found that Avi was another hidden dependency supplied by the app shell. The existing avatar component was moved unchanged to ui/Avi.tsx and imported by both App and Chat Options. The updated test suite includes this ownership contract. Verification passed on tested code head d19403803c3d8c851af2fbb6df5c8c8e6d73dcfc. Frontend Build reported 50 source/module tests and 5 offline Library tests passing, TypeScript and production Vite build, and the functional-wiring/offline/calling/launch audits passing. Student Frontend Contract, Student Contract, E2EE Security, E2EE Chat, B2B, AI Economics, AI Generation Architecture, Admin Route Contract, Study Navigation, Prepza Control API, and full Release Browser/Cross-System Regression also passed. The release run covered production image, disposable database and migrations, responsive mobile/tablet, B2B ledger, full PostgreSQL QA, online/offline generated-material journeys, screenshots, and cleanup. StudyHub Library Flow was skipped and is not counted as a pass. The later commits on the PR branch changed documentation only. PR #67 was squash-merged to main as 62cdf80f2652746593b58f131c939f95442b0446.


## 2026-11-05 — XP Progress extraction and route audit (PR #68)

The active XP Progress screen now has a feature-owned module. Its original 141-line component body was compared directly with the previous main source and is byte-for-byte identical after changing only the export declaration and narrowing the navigation callback to the only destination it uses. XP response types moved to types/gamification.ts. formatStudyTime moved to lib/studyTime.ts with its implementation unchanged; Profile continues to call the same helper. No route IDs, API URLs, methods, pagination rules, UI markup, or state transitions were changed.

A dependency check caught an important stale-code distinction: the study-streak and time-studied route cases currently render StudyActivityScreen, while older StudyStreakScreen and TimeStudiedScreen declarations remain inline but unreferenced by those route cases. We deliberately left those declarations untouched instead of wiring them into the routes or deleting them. This is a useful rule for future extractions: verify the active route target, not just the component name or old JSX implementation.

Verification on PR code head cc665bce25bb570abe659d33e675b5f8acba690a: Frontend Build [42006708377] passed 53 source/module tests, 5 offline Library tests, TypeScript, production build and architecture audits. Student Frontend Contract [42006708434], Student Contract [42006708489], Admin Route Contract [42006708384], B2B [42006708298], AI Economics [42006708562], AI Generation Architecture [42006708657], E2EE Security [42006708772], E2EE Chat [42006708473], Study Navigation [42006708393], and Prepza Control API [42006708504] passed. Release Browser/Cross-System Regression [42006708497] passed production image, disposable database/migrations/ledger, responsive browser, B2B ledger, 98/98 PostgreSQL QA, online/offline and generated-artifact browser journeys, screenshot upload, and cleanup. StudyHub Library Flow [42006708366] was skipped by workflow conditions. Subsequent commits on the PR branch updated documentation only; application source did not change after the tested code head.

Backend inventory for the next phase: app.py remains a global-app module with approximately 10,332 lines, 59 inline SQLAlchemy model classes, and 156 inline route decorators at the audited baseline. Existing register_* route modules and service/integration modules are valuable foundations, but db_runtime.py still monkey-patches SQLAlchemy.__init__, and some modules import app or its models at module import time. Keep the global app/db compatibility surface while extracting shared extensions first; defer app_factory.py until route registration and model imports no longer rely on partial app-module initialization. See REPOSITORY_REFACTOR_PLAN.md for the detailed sequence.


### Post-merge status — PR #68

PR #68 was squash-merged to main as 74dcebce5dd05ad08b5e3d77007cc5205f0b7bc0. The exact application-code head verified by Frontend Build and Release Browser/Cross-System Regression was cc665bce25bb570abe659d33e675b5f8acba690a; later PR commits were documentation-only. Main now imports XPProgressScreen from the gamification module, and the inline XP screen declaration is gone. This note does not claim separate post-merge CI ran on the squash commit.


## 2026-11-05 — backend shared-extension boundary (PR #70; verification pending)

The backend's first refactor slice isolates SQLAlchemy extension ownership without moving model classes or routes. The shared `db` instance is now defined in `extensions.py`, while `app.py` retains the legacy exported name by importing it. PostgreSQL engine defaults are configured before explicit `db.init_app(app)`, replacing the previous constructor monkey-patch.

The focused tests are intended to prove SQLite initialization, PostgreSQL option defaults and overrides, and the preserved import surface. Backend Shared Extension Contract [42010022947] and full Release Browser/Cross-System Regression [42010022682] passed. The first focused attempt failed because the workflow omitted the PostgreSQL DBAPI dependency; installing the pinned driver resolved the test-environment issue, and the rerun passed all six tests. This is not an app-factory conversion and does not complete backend extraction.


Verification update: the dedicated Backend Shared Extension Contract workflow initially failed because the test environment did not install `psycopg2-binary`, which SQLAlchemy needs when creating a PostgreSQL engine. The application requirements already pin this driver; the focused workflow was corrected to install the same version. Rerun 42010022947 passed compilation and all six tests. The full release browser/cross-system workflow 42010022682 remains in progress. Do not treat the backend boundary as merged or complete until that run passes.


PR #70 passed the dedicated extension contract and full release regression. StudyHub Library Flow was skipped by workflow conditions and is not claimed as passing. No schema, route, model, or business logic extraction occurred in this slice.


### PR #70 post-merge

The shared SQLAlchemy extension boundary is merged to main as 907658079a63a61439b42ea7de33d46ca31d0658. Focused extension contracts and the full release regression passed on the tested application-code head. This does not complete backend extraction: the central app still owns 59 inline ORM model declarations and 156 route decorators.

## 2026-11-05 — Notifications end-to-end module boundary (PR #69; final verification passed)

This extraction keeps the frontend and backend ownership boundary coherent. The UI component still receives the same app-shell navigation callbacks and now receives the existing generic empty/loading view as props. The existing module-level notification cache remains attached to the component's module and receives the same optimistic updates. The backend registration function receives app/db/Notification/require_csrf explicitly, so it does not import from app.py during module initialization. Existing notification preference helpers remain in app.py where other producers use them.

The new route module is a structural move, not a route rewrite: same HTTP URLs, handler names, methods, CSRF decorators, authentication and ownership checks, 24-hour announcement pinning, JSON fields/statuses, and commit behavior. The 110-line original handler block was compared byte-for-byte after indentation into the registrar. A focused source contract was added to guard route ownership, method/CSRF mapping, response fields, order, and compatibility helpers. Because this server-side change was added after the first front-end pass, do not reuse old CI evidence as proof for the expanded head.


## 2026-11-05 — PR #69 final verification: Library + Notifications full-stack boundary

After the first Library/Notifications UI extraction pass, the Notifications backend routes were added to the same PR rather than split into another PR. The branch was reconciled onto current main, retaining the already-merged PR #70 shared SQLAlchemy extension boundary. The original notification serializer and five route handlers were moved as a 110-line block; their source text is unchanged after indentation into `register_notification_routes(app, db, Notification, require_csrf)`. The registration call remains at the former route definition location, so endpoint registration order and public route behavior stay stable. App preference helpers remain where the rest of the notification-producing flows use them.

Final tested application-code head `0f61c64793cc32befb8ea22ba8ffedf68ef12412`: Frontend Build [42014965585] passed 69 source/module tests, 5 offline Library tests, TypeScript, full production build and audits; Student Frontend [42014965317], Student Contract [42014965345], Admin Route [42014965329], E2EE Security [42014965431], E2EE Chat [42014965239], B2B [42014965382], AI Economics [42014965486], AI Generation Architecture [42014965230], Prepza Control API [42014965409], Study Navigation [42014965246], Study Hub Runtime [42014965289], and Backend Shared Extension Contract [42014965594] passed. Release Browser/Cross-System Regression [42014965433] passed all steps, including 98/98 PostgreSQL QA, responsive mobile/tablet, B2B browser-to-ledger, online/offline generated artifacts, screenshot artifact upload, and service cleanup. StudyHub Library Flow [42014965411] was skipped by workflow conditions.

The refactor intentionally stops short of broad admin/chat/document/app-shell rewrites. Current code ownership after this slice: `app.py` retains 59 model classes and 151 inline route decorators; `notification_routes.py` owns five routes. All 156 route registrations still exist. This is a bounded route extraction, not a claim that the backend is complete. PR #69 was squash-merged to main after the final-head checks passed.

## 2026-11-05 — Backend academic catalog route extraction (PR #73)

The public academic catalog handlers were selected as a small, low-coupling backend slice: they only read active University/Program records and return the payloads used by signup, onboarding, and group creation. The extracted module receives `app`, `University`, and `Program` explicitly and does not import the global app module. The registration call stays in the same position after the model declarations and before signup.

The original `list_universities` and `list_programs` function bodies are byte-for-byte identical after de-indenting them from `register_academic_catalog_routes`. The registrar explicitly sets the old endpoint names so Flask's endpoint identifiers remain stable. Five focused tests protect the route mapping, method set, active-only behavior, ordering, 404 body, and JSON shape. They passed in [Backend Academic Catalog Route Contract run 42019950835](https://github.com/apexstudying-cmd/prepza/actions/runs/42019950835).

The final release regression [run 42019950561](https://github.com/apexstudying-cmd/prepza/actions/runs/42019950561) passed the production image build, PostgreSQL/Redis startup, migrations and SQL ledger, app startup, responsive browser checks, B2B browser-to-ledger regression, 98/98 disposable PostgreSQL QA tests, online/offline generated-artifact journeys, screenshot upload, and service cleanup. Related student/admin/B2B/E2EE/AI/navigation/control API workflows passed. No model, schema, migration or app-factory changes were part of this extraction.

At this source checkpoint, `app.py` is 10,191 lines with 149 inline route decorators and 59 model declarations. All 156 routes are still registered: 149 in `app.py`, five through `notification_routes.py`, and two through `academic_catalog_routes.py`. The number of module-owned routes is increasing, but the root Flask application remains global and the ORM models have not yet been extracted.

### Post-merge status — PR #73

The academic catalog route boundary is merged to `main` as `d57cfecde2c98b59eec867c70cca4270ed2b1e73`. It is a narrow extraction of two read-only endpoints, not a route rewrite. The root app still owns 59 inline model classes and 149 inline route decorators; five notification routes and two academic-catalog routes now have module-owned registration.

## 2026-11-05 — Academic catalog model extraction (PR #74)

This follows the prior route extraction with a matching ownership move for the two academic catalog models. The classes were simple and had no ORM relationships or custom mapper logic; `Program.university_id` keeps the same string foreign-key target `university.id`. Their module imports the existing global `db` extension, rather than creating another SQLAlchemy instance. `app.py` imports the class names back at the same position so existing callers using `from app import University, Program` still see the same classes. The original 864-character model block compares byte-for-byte with the new declarations.

Why the import position matters: `User` declares string foreign keys to the academic tables before these model classes are registered, while `ContentItem` and later declarations follow them. Keeping the moved classes at this location preserves model registration order and allows the shared metadata to resolve table references without duplicating tables. The new contract verifies shared metadata, table/column definitions, nullability, uniqueness/defaults, the Program FK, and the app compatibility import. Backend Shared Extension Contract [42021795293] passed 10/10 tests; full release regression [42021795474] and related contracts passed.

The current tested source is 10,174 lines in `app.py`, with 57 ORM model classes inline and the two academic models in `academic_models.py`. There are still 59 model classes in the same metadata; this is an ownership relocation, not a schema/model redesign. No migrations were required or added.

### Post-merge status — PR #74

The academic catalog model ownership move is merged to `main` as `6b82aba7bd7d167488c4a0e9921be6deb50a7648`. The app compatibility exports remain in place; `academic_models.py` uses the single shared SQLAlchemy extension and keeps the same 59-model metadata. The current root entry point is 10,174 lines, with 57 inline model declarations and 149 inline route decorators.


## 2026-11-05 — Morio AI Tutor screen extraction (PR #75)

This extraction moves the active Morio tutor screen, its document picker/message types, and its session-scoped cache into one feature-owned module. The cache stays at module scope rather than component state so it still survives the tutor screen unmounting, just as it did when declared in App.tsx. The existing app-shell error display, delayed loading wrapper, and tutor skeleton remain shared and are supplied through typed props.

An import-graph check found no prebuild transform that rewrites AITutorScreen. The original 183-line function body was directly compared against main and remained byte-for-byte identical after only the module export/signature normalization and explicit shell-component props. The new contract test covers route wiring, document selection, tutor API endpoints/payload, cache reuse, CSRF, heartbeat, and existing 429/503 feedback. Frontend Build and full release browser/cross-system regression passed on code head `f5f8afb34a8d74c742de4b4d33762ec882b05a81`, along with student, AI-generation, E2EE, B2B, admin, study-navigation and control API contracts. StudyHub Library Flow was skipped and is not counted as passing.


## 2026-11-05 — Splash and Edit Profile feature boundaries (PR #77)

The existing SplashScreen (63-line extracted module) and EditProfileScreen (224-line extracted module) now live in frontend/src/screens/onboarding/SplashScreen.tsx and frontend/src/screens/profile/EditProfileScreen.tsx. The App.tsx source is 11,591 lines on this PR branch, down from 11,853 lines before these two moves. The component bodies were directly compared to the base main declarations and matched byte-for-byte after only the documented module signature/dependency adjustments.

A source-transform dependency surfaced during the SplashScreen move: the Study Navigation prebuild patch historically searched for an inline const [state, setState] marker inside App.tsx and returned early whenever its marker already existed. That meant it could silently skip new offline-startup behavior after the component became module-owned. The fix keeps the app-shell navigation callback in App.tsx, injects it into the extracted screen, applies the offline-resume checks in the module, and removes the early return so existing transformations remain idempotent and can update extracted modules. The runner and workflow now assert the module-owned contract rather than the old inline declaration.

The first PR-head attempts exposed the expected integration gaps: a stale source-count assertion and a missing callback parameter in the transformed screen. Both were fixed with focused regression assertions. The final Frontend Build [42030603950] passed 76 source/module tests, 5 offline Library tests, TypeScript, service-worker checks, production build and architecture audits. Student, Admin, B2B, AI, control API, and E2EE workflows passed on the tested head. Full Release Browser/Cross-System Regression [42030603969] also passed production image, disposable PostgreSQL/Redis, all 43 migration files and controlled ledger, app startup, mobile/tablet browser checks, B2B browser-to-ledger metering, 98/98 PostgreSQL QA, online/offline Study Hub and generated-artifact journeys, screenshot upload, and cleanup. Later commits on this PR are documentation-only.

This PR keeps the two screen extractions and their transform/test updates together as one reviewable PR. No screen behavior or business logic was intentionally rewritten.


## New Chat extraction follow-up — PR #77

NewChatScreen was moved to frontend/src/screens/chat/NewChatScreen.tsx (159 lines); App.tsx is now 11,440 lines, 413 fewer than the initial 11,853-line baseline. Its component body was verified byte-for-byte against base main after normalising only module export and callback type. The test protects the existing debounced search, direct chat reuse/create, group validation/create, CSRF headers, and navigation behavior.

Latest Frontend Build [42031983870] passed 78 source/module contract tests, 5 offline Library tests, TypeScript, service-worker validation, production build, and architecture audits. Student, Admin, B2B, AI, control API and E2EE workflows passed. Full Release Browser/Cross-System Regression [42031984075] passed on the New Chat code head: production image, 43 migration files and controlled ledger, responsive browser checks, B2B metering, 98/98 PostgreSQL QA, online/offline Study Hub and generated-artifact journeys, screenshot upload, and cleanup. Subsequent PR commits are documentation-only.


## Time Studied and Share Opportunity extractions — PR #77

Moved TimeStudiedScreen (61-line module) and ShareOppForm (45-line module) out of App.tsx. The component bodies were byte-for-byte matched to base main after normalising only module exports and narrowed callback types. New source contracts protect study-time period selection, fetch/cancel/format/navigation behavior and opportunity form fields, categories, controlled description, and navigation. Latest Frontend Build [42034151911] and Release Browser/Cross-System Regression [42034151448] were still running when this note was written; await both before claiming verification.


## Student Profile extraction follow-up — PR #77

StudentProfileScreen and its PublicProfile/FollowSummary types were moved into frontend/src/screens/profile/StudentProfileScreen.tsx (164 lines). App.tsx is 11,286 lines, down 567 from its 11,853-line starting point. The component body matches base main byte-for-byte after normalising only the module export and narrowed callback/back-screen types. The state type was narrowed to the two actual back destinations without changing runtime behavior.

The profile module contract covers profile/follow-summary loading, private-profile rendering, follow/unfollow and pending states, direct chat creation, chat-options routing, and profile statistics. Frontend Build [42033518073] passed 80 source/module tests, 5 offline Library tests, TypeScript, service-worker validation, production build and architecture audits. Student, Admin, B2B, AI, control API and E2EE Chat checks passed. Full Release Browser/Cross-System Regression [42033518119] and E2EE Security [42033518226] were still running at note time.


## Study Streak extraction — PR #77

Moved StudyStreakScreen plus its local response types into the gamification module (214 lines), removing 205 lines from App.tsx. Its UI/logic body is unchanged from base main after export/type normalisation. New tests cover the streak request, cancellation, calendar interaction, month movement, milestones and existing navigation. The first CI pass caught a missing share-sheet destination in TimeStudiedScreen's narrowed callback type; this was corrected and explicitly covered. Frontend Build [42034876037] passed on the corrected code head (86 frontend source/module tests, 5 offline Library tests, TypeScript, production build, architecture audits and launch-wiring verification). Release Browser/Cross-System Regression [42034875673] remains queued/in progress and is still required.


## Profile screen extraction — PR #77

Moved ProfileScreen and its PROFILE_CACHE into the profile module. Moved shared ProfileMe/HomeDocument contracts into types/profile.ts and GamificationSummary into types/gamification.ts. Kept route dispatch, app state and SkeletonProfile implementation in App.tsx. The screen body matches base main after only export/prop/callback type normalisation. Tests cover profile data APIs, cache, tabs, cancellation, university/program resolution and navigation. Frontend Build [42036291254] passed: 88 frontend source/module contracts, 5 offline Library tests, TypeScript, production build, architecture audits and launch-wiring verification. A typecheck caught the ProfileScreen's dynamic route casts; a local ProfileScreenRoute union now expresses the same existing destinations. Release Browser/Cross-System Regression [42036291297] and remaining workflows are queued on this code head.


## Document Ready extraction — PR #77

Moved DocReadyScreen into the study feature module and DocumentDetail into types/documents.ts. The existing TopBar is injected from App.tsx; route dispatch remains unchanged. Body comparison against base main passed after export/prop/route-type normalisation. Focused contracts protect document loading, metadata and all existing action destinations. Frontend Build [42036938429] passed on code head 74b8fac: 90 frontend source/module contracts, 5 offline Library tests, TypeScript, production build, architecture audits and launch-wiring verification. Full Release Browser/Cross-System Regression [42036938563] and remaining workflows are queued.


## 2026-11-09 — Public-shell route extraction consolidated into PR #77

The previously separate public-shell route change is now carried by the main frontend integration branch so the refactor can be reviewed as one coherent PR. Three existing handlers moved to `public_shell_routes.py`; explicit dependencies avoid an import of partially initialized `app.py`. The original endpoint names, paths, GET/HEAD/OPTIONS behavior, service-worker headers, `/health` limiter exemption, database probe, safe expiry sweep, and success/error JSON responses are covered by focused tests. The workflow now compiles the new module and runs both public-shell and academic-catalog route contract suites on relevant pull requests and main pushes.

This is implementation documentation only until the combined PR head finishes CI. Do not claim route extraction verification, release readiness, or completion based solely on earlier PR #76 checks; rerun evidence on the exact consolidated head.

PR #76 is now closed as superseded, not merged. Its implementation is represented in consolidated PR #77; all verification claims must refer to the final combined PR #77 head.

## 2026-11-09 — Consolidated refactor verification closeout

Verified against the exact PR #77 head `b37cad55f3fb6e389dead1d4ca19df2f31265674` (base `main` at `459c96cd7179810499edbec266e1f5deab3f9d4c`). PR #77 contains 30 changed files (+2,191/−1,236 lines) and remains open, unmerged, and mergeable. On this exact head, 16 GitHub Actions workflows passed: Frontend Build; Study Navigation Polish; Student Frontend Contract; Student Contract Validation; Admin Route Contract; Prepza Control API; Backend Shared Extension Contract; Backend Academic Catalog Route Contract; B2B Contract Validation; AI Generation Architecture; AI Economics Validation; E2EE Chat Validation; E2EE Security Regression; Study Hub Runtime Regression; Kokoro GPU Worker Validation; and Release Browser and Cross-System Regression. (The workflow inventory contains 16 successful runs plus one skipped run.)

Release Browser and Cross-System Regression [run 42581515451](https://github.com/apexstudying-cmd/prepza/actions/runs/42581515451) passed on this exact SHA: production image build; disposable PostgreSQL/Redis startup; Alembic migrations and controlled migration-ledger checks; app startup; mobile/tablet responsive browser checks; B2B browser-to-ledger metering regression; full disposable PostgreSQL QA; online/offline and generated-artifact browser journeys; responsive screenshot upload; and service cleanup. The separate StudyHub Library Flow [run 42581515401](https://github.com/apexstudying-cmd/prepza/actions/runs/42581515401) was skipped by workflow conditions and is not counted as a pass. The failure-log collection step was skipped because the job succeeded.

At this exact PR head, `frontend/src/App.tsx` is 10,745 lines and `app.py` is 10,139 lines. This is a structural refactor, not completion of all repository modularization: both root files remain substantial and further bounded extraction can continue later. No production deployment, live provider verification, or production-database migration is implied by these CI results.

PR #77 remains open and unmerged. These checks verify the integration branch only; `main` does not contain these changes until the PR is merged. Do not merge without the user's explicit approval.

## 2026-11-09 — Admin feature boundary and CI evidence

Admin frontend code has been moved out of `App.tsx` into `admin/AdminPlatform.tsx`, `AdminSection.tsx`, `AdminPanels.tsx`, and `AdminShared.tsx`. The app shell now imports the admin platform. Admin section IDs and route dispatch remain unchanged; shared admin types/primitives and independent domain panels have explicit owners. The central AdminSection remains a stateful 1,921-line component; further per-tab extraction must preserve lifecycle, permission, API and CSRF contracts.

The prebuild control-settings transformer now resolves the extracted AdminSection file first (falling back to the older inline App location on branches that have not adopted the module). The transformer test verifies current canonical Library academic-context code and idempotency. Morio icon-count and admin module-boundary contracts were updated to follow the feature modules.

Exact code head `49e2782b911e154fc649f50d4d0356944fe72d1c` passed Frontend Build, Student Frontend, student contracts, E2EE, Admin Route, Prepza Control API, B2B, AI, Study Navigation, backend extension/catalog contracts, Kokoro, and the complete Release Browser/Cross-System Regression (run 42593752604). Release regression included disposable DB migrations, mobile/tablet, B2B metering, full PostgreSQL QA, online/offline generated-artifact journeys, screenshots, and cleanup. StudyHub Library Flow was skipped by conditions; it is not counted as a pass. See the exact workflow links in `docs/qa/actualtest.md`.

Next: the user reported that Shop's visual design and end-to-end experience do not match expectations. Reopen the Shop UX gate and audit it against `docs/ux/SHOP_UX_UI_STANDARD.md` and `docs/qa/SHOP_USER_FLOW.md`. Initial code inspection found keyboard accessibility, touch-target, filter/empty-state, loading and design-token consistency issues to validate on phone/tablet before changes.

## 2026-11-09 — Shop UX remediation notes (verification pending)

The user's report is valid product feedback: passing Shop API/payment integration tests did not prove that the visual hierarchy and complete user journey felt consistent with Prepza. Source review found several fixable Browse issues. We added a semantic listing-card button with an accessible name, minimum 44px navigation/back targets, active-filter indication plus a clear action, a dedicated filtered-empty state, first-load card skeletons, and a navy/gold header aligned to the My Study screen.

The first attempt at skeletons would not have appeared during initial Browse because an earlier generic loading return intercepted that branch. The loading guard was narrowed to keep that generic path for other Shop pages while allowing Browse to render its skeleton. The browse fetch now explicitly enters loading only when no exact-query cache snapshot exists, then clears loading on success or current-request failure; the existing stale-cache fallback and request-sequencing guard remain intact.

A new `tests/test_shop_ux_contract.py` was added to the Frontend Build source-contract test list. At this point the final PR head has no returned GitHub Actions runs/statuses, so the new test and build have not been claimed as passing. Next: verify the exact head, capture phone/tablet browser screenshots, and walk buyer, seller, payment recovery, saved listings, reporting and admin moderation. Keep the Shop UX gate open until those checks pass.

## 2026-11-09 — Shop screenshot review and follow-up

The first responsive screenshot artifact (run `42594995289`) was useful even though the browser job failed: the refreshed header and filter panel fit phone/tablet viewports without horizontal overflow, but a single result remained narrow because the listing grid used `auto-fill`. The browse, seller-owned, saved and skeleton grids now use `auto-fit`, which collapses unused tracks and lets a lone listing fill the available width.

The browser job's failure was a stale test expectation for the former header tagline. The refreshed Shop header uses a shorter heading and separate contact disclaimer; the browser test now waits for both, then uses the new accessible back-button names. It did not reach the later stale-cache/form checks, so this is a corrected test selector, not a passing end-to-end journey.

The listing editor now uses a real `form` and one submit path, making existing `required` fields effective in browser validation. The `ShopButton` component defaults to `type="button"`; the save action explicitly submits the form. The UX contract also protects the 44px target guidance, semantic nav/current page, filter recovery, one-result grid sizing and native form semantics.

The refreshed source and browser journey were tested in release run `42595814104` on code head `91ae94195bd21be3142a9216a44bebcea78bc18e`; the run was still in progress at the time of writing. Refresh all evidence against the final PR head before marking Shop complete.

### Frontend verification update — code head `91ae94195bd21be3142a9216a44bebcea78bc18e`

Frontend Build [42595814116](https://github.com/apexstudying-cmd/prepza/actions/runs/42595814116) passed: 112 frontend/source-contract tests, 5 offline Library tests, functional wiring and ORM/schema drift audits, TypeScript, service-worker validation and production build. The Shop UX source contract is included. Full Release Browser/Cross-System Regression [42595814104](https://github.com/apexstudying-cmd/prepza/actions/runs/42595814104) had passed disposable service startup and both migration stages but was still running the remaining app/browser/database stages at this update. Do not treat Frontend Build as a substitute for the release regression.

### Responsive browser result

Release Browser run `42595814104` passed the mobile/tablet responsive browser step on code head `91ae94195bd21be3142a9216a44bebcea78bc18e`. The updated Shop copy and accessible back-button selectors worked through phone-small, phone-standard and tablet-portrait. The run advanced to B2B browser-to-ledger testing; the full PostgreSQL and online/offline browser journeys were still outstanding. Keep the release gate open until the whole run passes.

### Full disposable PostgreSQL QA result

Release Browser run `42595814104` also completed the full disposable PostgreSQL QA suite successfully on code head `91ae94195bd21be3142a9216a44bebcea78bc18e`. The online/offline and generated-artifact browser journeys remained in progress, so the overall release regression is not yet closed.

### Complete release regression milestone and follow-up

Release Browser run `42595814104` passed on code head `91ae94195bd21be3142a9216a44bebcea78bc18e`: production image, disposable database/migrations, mobile/tablet, B2B metering, full PostgreSQL QA, online/offline generated-artifact browser journeys, screenshot upload and cleanup. Frontend Build `42595814116` also passed 112 source/transform tests, 5 offline Library tests, audits, TypeScript and production build. StudyHub Library Flow was skipped.

After inspecting the new phone-small screenshot, a follow-up was made for fixed bottom-nav clearance: Shop now has safe-area-aware bottom padding, and the browser journey checks that `Save & publish` can scroll fully above the global nav. This follow-up is on code head `d1a5fd8adb49aff443f7578d861b5cf7c7014d65`; its Frontend Build and Release Browser runs are queued and must pass before the UX item is closed.

### Bottom-nav clearance Frontend Build

Frontend Build `42596828203` passed on code head `d1a5fd8adb49aff443f7578d861b5cf7c7014d65`: 114 source/transform contracts, 5 offline Library tests, audits, TypeScript and production build. The responsive browser run `42596828231` is queued to verify the safe-area-aware scroll padding and the seller submit action above the fixed nav.

### Bottom-nav assertion harness correction

Run `42596828231` captured the Shop form with Save & publish above the fixed bottom navigation on phone-small. The check then raised `KeyError: 'bottom'` because Playwright bounding boxes expose `y` and `height`, not `top` and `bottom`. The script now compares `y + height` to the nav's `y`; the next run on code head `76fcff95c025536ab5e7f6270184d411d92271bd` must pass before this is closed.

### Playwright bounds correction Frontend Build

Frontend Build `42597710544` passed on code head `76fcff95c025536ab5e7f6270184d411d92271bd`: 114 source/transform contracts, 5 offline Library tests, audits, TypeScript and production build. The corrected responsive browser assertion remains pending in Release Browser `42597710733`.

### Bottom-nav clearance responsive pass

Release Browser `42597710733` passed phone-small, phone-standard and tablet-portrait. The corrected bounding-box assertion passed for the Shop form's Save & publish action above the fixed global nav on all three viewport profiles. Image build, disposable database startup and migration checks passed; B2B, full PostgreSQL QA and generated-artifact browser journeys remained in progress.

### AdminSection controller/view split

AdminSection is now a 172-line dispatcher; state/effects/API/CSRF remain in the 934-line controller hook; core and platform views are 783 and 368 lines. The view components use typed controller Picks and do not call APIs. Source-contract tests passed (118 frontend/source tests plus 5 offline Library tests) on run `42599305452`; TypeScript on that run failed only on two missing `AdminPayment` type references, which were fixed by adding the type-only import. Prepza Control API `42599433232` and Backend Shared Extension Contract `42599433202` passed. The latest code head still needs a fresh Frontend Build/TypeScript pass; do not mark this split fully verified yet.


### AdminSection split — exact-head verification correction

The missing type-only `AdminPayment` import was fixed before code head `82b792a64aeec6af70e38e508c44afca33666c1e`. Frontend Build [42599433294](https://github.com/apexstudying-cmd/prepza/actions/runs/42599433294) then passed, including TypeScript and production build. Release Browser and Cross-System Regression [42599433357](https://github.com/apexstudying-cmd/prepza/actions/runs/42599433357) passed the complete disposable production-image/database/migration, responsive phone/tablet, B2B, PostgreSQL QA and online/offline generated-artifact journey. There were 16 successful workflows and one skipped StudyHub Library Flow workflow. The later PR #77 commits through `7d6fa6545c8c4bb666a7690e62752eee8ca209e1` are documentation and comment-only workflow clarifications; no runtime application code changed after the verified code head. The Admin view split is therefore CI-verified; broader Shop buyer/seller/admin journeys remain open.


### 2026-11-11 — Admin domain-panel split

AdminPanels was split into `AdminGrowthPanels.tsx` (531 lines) and `AdminDomainPanels.tsx` (728 lines); `AdminPanels.tsx` now re-exports the same seven named components. Existing component bodies and the AdminSection import surface were preserved. Added a focused boundary test and updated the prior source contract that had assumed the component definitions remained in AdminPanels.tsx. Frontend Build [43001624586](https://github.com/apexstudying-cmd/prepza/actions/runs/43001624586) passed: 120 source/transform tests, 5 offline Library tests, functional-wiring audit, ORM/schema audit, TypeScript, service-worker validation and production build. Full Release Browser [43001624499](https://github.com/apexstudying-cmd/prepza/actions/runs/43001624499) was still running when this note was written.


### 2026-11-11 — PR #77 exact-head full release regression

Release Browser and Cross-System Regression [run 43001889849](https://github.com/apexstudying-cmd/prepza/actions/runs/43001889849) passed on exact PR #77 head `949530b97fea9df8557eddbd408f2c667130c511`. The job built the production image; started disposable PostgreSQL/Redis; passed Alembic and controlled migration-ledger checks; passed phone-small (360x800), phone-standard (390x844), and tablet-portrait (768x1024) browser checks; passed B2B browser-to-ledger metering; passed the full disposable PostgreSQL QA suite; passed online/offline Study Hub and generated-artifact journeys; uploaded 12 responsive screenshots (artifact [prepza-mobile-responsive-screenshots](https://github.com/apexstudying-cmd/prepza/actions/runs/43001889849/artifacts/13845874778)); and cleaned up disposable services/volumes. Frontend Build [run 43001890115](https://github.com/apexstudying-cmd/prepza/actions/runs/43001890115) also passed on the same exact head. Of 17 workflows on the head, 16 succeeded and StudyHub Library Flow was skipped by workflow conditions; the skipped workflow is not counted as a pass. This verifies the PR branch, not production deployment or live provider behavior.

The 12-image responsive artifact was reviewed. The Shop screen is responsive at the tested sizes, but its shell still looks more like a standalone mini-app than Home; the tall navy header/subnavigation, dense typography and listing-card proportions need a visual-system pass. Responsive checks are not a visual design sign-off. Dedicated Shop buyer/seller/admin runtime journeys and real Paystack/R2 checks remain open. No production deployment or merge was performed.


### 2026-11-11 — Podcast Player and Shop visual/role journeys closed on PR #77

PodcastPlayerScreen extraction is complete and verified. The module is 349 lines; App.tsx is 5,034 lines and app.py is 9,643 lines at code head `76a435d91db27ca09292e20d16c31ec2b34c9884`. A service-worker edge case was fixed: offline API cache could return a `ready` podcast descriptor containing a remote audio URL, so the player now prefers the locally persisted account-scoped Blob before accepting a URL while offline. The exact-head release log confirms hidden-tab playback credit, paused-playback no-credit, 12 privately owned generated-material caches, zero offline generation POSTs, cached podcast Blob playback and reload recovery.

Shop received a focused visual pass: underline section tabs replace rounded standalone pills, listing image/placeholder height is 124px, and price/title/meta hierarchy is clearer while existing routes, touch targets, colors, product rules and global navigation remain unchanged. I downloaded and inspected the responsive artifact at phone-small, phone-standard and tablet-portrait, plus buyer detail, Saved, seller My Listings and admin moderation screenshots. The screen now reads more consistently with Home's navy/gold header and white-card language; this is not a student usability study or release sign-off.

The new `scripts/test_browser_shop_journeys.py` is wired into the release workflow. Its real-browser buyer path verifies detail, WhatsApp visibility, save and Saved-page persistence, report submission and in-app contact. Seller verifies My Listings, pause, mark sold and the paid listing form. Admin verifies approve/reject, report resolution and a documented payment-review allow-retry. The approval fixture uses a synthetic uploaded-photo key to satisfy the moderation rule; it does not verify R2 storage. The first test-fixture attempt correctly hit the server's no-photo approval guard and exposed restrictive chat-participant cleanup; the fixture was corrected without relaxing the product rule.

Frontend Build [43023202179](https://github.com/apexstudying-cmd/prepza/actions/runs/43023202179) and exact-head Release Browser/Cross-System Regression [43023202418](https://github.com/apexstudying-cmd/prepza/actions/runs/43023202418) passed on `76a435d91db27ca09292e20d16c31ec2b34c9884). Release job: production image, disposable migrations/ledger, responsive phone/tablet, buyer/seller/admin Shop journeys, B2B browser-to-ledger, 99 PostgreSQL tests, online/offline lifecycle and generated-artifact replay, screenshot upload and cleanup. Podcast evidence includes `cached podcast descriptor and actual audio Blob open offline` and `Podcast survives reload and reopens from its cached Blob`. Sixteen of 17 workflows succeeded; StudyHub Library Flow was skipped. Artifact [13855748767](https://github.com/apexstudying-cmd/prepza/actions/runs/43023202418/artifacts/13855748767).

Live Paystack sandbox and R2 object/header verification remain open; Shop release status stays IN_PROGRESS and overall release BLOCKED. PR #77 remains open/unmerged. No live payment, deployment, paid service, or production data operation was performed.


## 2026-11-12 — Consolidated architecture merge and Shop role journeys

PR #77 was deliberately kept as one consolidated integration rather than splitting the remaining refactor into several small PRs. After the exact code head 3fcc2b3fbd9605c14c22a6b587475a779d559150 passed the frontend build and full release-browser regression, it was squash-merged to main as 48a11afa5ca9b582d656cd83030f5dfefc87e22f.

### What the final boundary looks like

- App.tsx remains the composition root, but it is now 5,034 lines rather than the earlier 8,903-line checkpoint before the Admin extraction. This is a structural ownership improvement, not a claim that the repository's total LOC fell by the same amount.
- Admin's dispatcher, controller and render-only views are separated. AdminSection.tsx is 172 lines; useAdminSectionController.ts is 934; core/platform views are 783/368; growth/domain panels are 531/728. The controller hook remains unconditional so switching sections does not reset the original state/effect lifetime. The compatibility barrel preserves the existing Admin panel imports.
- Podcast Player is a 349-line feature module. The offline player now prefers its account-scoped cached audio Blob before accepting a service-worker ready descriptor that may still contain a remote URL. This protects actual offline playback and reload recovery.
- Backend public-shell routes and selected Learning, Study, Document and Library model declarations have feature-owned modules. app.py remains 9,643 lines; the global Flask app and many routes/services are not yet decomposed.

### What the Shop pass taught us

Responsive layout checks alone did not prove that Shop felt like the rest of Prepza. The final visual pass used compact underline tabs rather than standalone rounded section pills, a shorter 124px listing image/placeholder, clearer title/price/metadata hierarchy, existing navy/gold tokens, white card surfaces and the existing fixed global navigation. We inspected the 16-image [artifact 13856133486](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634046/artifacts/13856133486) at phone and tablet widths, including buyer Saved/reported, seller and admin moderation screens.

The dedicated browser journey now checks three distinct roles instead of treating a successful browse page as end-to-end evidence. Buyer verifies detail, save/Saved, report and direct contact. Seller verifies My Listings, pause/sold and the KES 100/30-day paid form. Admin verifies approve/reject, report resolution and payment-review handling. The admin fixture uses a synthetic uploaded-photo reference, and the payment tests use mocks; these are not real R2 or Paystack provider tests.

### Verification and what remains

Frontend Build [43024634109](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634109) passed 124 source/transform contracts, 5 offline Library tests, audits, TypeScript, service-worker validation and production build. Release Browser [43024634046](https://github.com/apexstudying-cmd/prepza/actions/runs/43024634046) passed production-image and disposable database setup, Alembic/ledger, phone/tablet, all Shop role journeys, B2B, 99 PostgreSQL tests, offline/generated-material replay, screenshots and cleanup. Sixteen of 17 applicable workflows succeeded; StudyHub Library Flow was skipped.

The next architecture work must remain bounded and behavior-preserving: ChatDetail/Chats, DocumentStudy/Reader, generation flows, Home/Explore and app-shell orchestration. Backend app.py still needs careful route/service/model extraction. Release work remains blocked by the current-head populated-database migration/backup-restore rehearsal, Paystack/SES/OpenAI/R2/audio-GPU provider checks, page-text migration/backfill and human citation review, external Sentry delivery/request-ID propagation, and the known B2B viewability limitation. No production changes or paid provider operations were performed.

## 2026-11-12 — migration preservation and model-trace ownership

The populated-database rehearsal is now current through Alembic revision `20261030_shared_study_streak`. The important improvement over a fresh-database migration test is that the workflow first creates a representative database at an earlier revision, inserts an existing document-content row and generated material, and only then runs `alembic upgrade head`. It verifies the original document/material rows still exist, the new nullable material reference and foreign key are correct, and the Shop payment-review and shared-streak schema is present. This is evidence that the migration preserves representative existing data; it is not permission to apply migrations to production.

The same workflow also performs a PostgreSQL 17 custom-format dump and restores it into a separate empty database. It checks the Alembic revision, 116 public-table count, sentinel row, and a SQLAlchemy read through the application. The restore database is disposable and removed after the job.

A separate QA trace failure exposed a documentation/ownership issue: the manifest still searched for `StudyTimeLog`, `StudyStreak` and `DocumentPageText` inside `app.py` after those models moved to feature-owned modules. The fix changes the manifest paths to `study_models.py` and `document_models.py`. The trace then passed all 11 features with zero failures/warnings on runtime code head `0f393bd011d6047915cbb12a15acac87f21102c0`; the current main commit `09bd1d82910d83797da2303a9f42afbd1739fbfe` is a documentation-only reconciliation. The lesson is that a successful extraction must update code ownership maps and QA trace manifests together; otherwise a stale trace can report a false red even when the model is correctly registered elsewhere.

The current full browser run is on `0f393`, while migration/restore passed on its parent `732760`. Even though the intervening commit is only a QA manifest path correction and does not alter runtime code, the final release gate still requires a combined one-SHA rehearsal. Do not silently combine adjacent-SHA evidence into a PASS for `clean_full_regression`.

## 2026-11-13 — architecture candidate contract reconciliation

The candidate initially exposed four verification mismatches:
- Two subscription tests raised `NameError: SUBSCRIPTION_PLAN_DURATIONS_MONTHS` after app-factory extraction. Restored the existing `PAYSTACK_BASE_URL` and Plus/Pro one-month duration map in the Flask compatibility module and added a source contract. This preserves billing behavior.
- The generation contract expected the old inline `setRaw(res.mind_map)`. The active owner normalizes through `mapRoot(payload)` and stores with `setMap(root)`; the assertion now follows the extracted owner and still checks the canonical `mind_map` key.
- The navigation contract searched `App.tsx` for inline `BottomNav`; it now reads `frontend/src/navigation/BottomNav.tsx` and asserts the same five labels, accessible names, current-page state and 44px targets.
- ChatDetail contracts now assert app-shell wiring for profile callbacks, allowed upload extensions, maximum attachment size, loading composition and chats/options/profile transitions.

These are source-owner/compatibility corrections, not weakened tests. On exact candidate `0c29859b3eb3b7acf3593e97eb9d08c57ac96acc`, Frontend Build passed 170 source/transform tests plus 5 offline Library tests; Backend Shared Extension passed 45 tests; Release Browser passed 99 PostgreSQL tests and responsive, Shop, B2B, offline and generated-artifact journeys.

PR #80 was closed after confirming the same active ChatDetail boundary is integrated in #79. Current sizes are `App.tsx` 3,051 lines and `app.py` 8,791 lines. AdminSection, DocumentReader, ChatDetail, Home/Explore, generation and app-shell/navigation boundaries are module-owned, but remaining active inline screens and backend route groups mean architecture work is not complete.

### 14 November 2026 — Shop E2EE fixture and Admin Platform clearance

Release Browser run [43566068845](https://github.com/apexstudying-cmd/prepza/actions/runs/43566068845) on intermediate candidate `98fd8969ff286c3e7bb322d51a22afc8eaa75550` exposed two actionable issues. The buyer fixture was the only participant that had logged in, so the seller had no registered E2EE public key. The direct-chat fetch bridge correctly refused to create an encrypted message without the peer key. The browser test now logs in the seller first, waits until `/keys/{seller_id}` exposes the registered public key, and reuses that authenticated context for the seller journey. On final candidate `edcfad751e4f3774e297219ecbb4c22cc31ef854`, Release Browser [43566535290](https://github.com/apexstudying-cmd/prepza/actions/runs/43566535290) logged successful seller identity registration, ChatDetail load, buyer in-app message, seller pause/sold and admin approve/reject/report/payment-review.

The same intermediate run measured the Admin Platform floating control bottom at 776px and primary navigation top at 782.5px: a 6.5px gap failed the 8px clearance assertion. `frontend/src/navigation/AppShell.tsx` now positions the existing control at `calc(76px + env(safe-area-inset-bottom, 0px))`; the final exact-head browser run passed. The five navigation items and admin visibility rule were not changed.

The PostgreSQL rehearsal workflow now triggers for `**/*.py`, `frontend/**`, Dockerfile, Compose, requirements, Alembic/schema and workflow changes. This prevents a frontend candidate from missing the exact-SHA database/restore rehearsal. Both backup jobs passed on `edcfad751e4f3774e297219ecbb4c22cc31ef854` in [43566535421](https://github.com/apexstudying-cmd/prepza/actions/runs/43566535421).


## 2026-11-14 — Upload flow extraction and contract ownership

The connected active Upload flow was extracted as one feature boundary in the existing consolidated PR #79. App.tsx remains the route and active-document state owner. UploadFlowScreens.tsx owns the existing Upload, post-upload choice and Processing components, with the app's TopBar injected as a typed component prop. The screen bodies were moved without redesigning their state, effects, API calls, retry behavior, JSX or route transitions.

The dependency split is explicit:
- frontend/src/lib/fileUtils.ts owns the existing extension parser and SHA-256 helper.
- frontend/src/screens/upload/uploadConfig.ts owns the same eight accepted upload extensions, 50 MiB document limit, 20 MiB chat attachment limit and JPG/JPEG/PNG image types.
- ChatDetail and ChatOptions continue to receive the same shared helpers/limits from the app shell.
- AppShell no-nav rules, route union, Quick Actions and bottom navigation are unchanged.

The preservation contract covers the signed-in /me/CSRF request, document registration payload, signed storage PUT, one retry only for a 409 confirmation response after 1.5 seconds, duplicate registration path, local-first offline File persistence, explicit private-by-default Library choice, 2.5-second Processing poll, terminal states and timer cleanup.

The first Frontend Build attempt after extraction exposed a real source-ownership assumption: scripts/test_morio_identity_contract.py counted the Processing screen's canonical /icon-192.png mark inside App.tsx. Once the component moved, that source count fell even though the image was still present in the active React screen. The contract was corrected to count the new UploadFlowScreens owner while retaining the original minimum count. This is a test-owner retarget, not a weakened assertion. Final Frontend Build [43570716681](https://github.com/apexstudying-cmd/prepza/actions/runs/43570716681) passed 179 source/transform tests, 5 offline Library tests, audits, TypeScript, service-worker validation and production build.

Exact candidate c494d147393035ac40bc8875f62d1ff6339c477a also passed Release Browser [43570716679](https://github.com/apexstudying-cmd/prepza/actions/runs/43570716679) and PostgreSQL Backup Restore [43570716644](https://github.com/apexstudying-cmd/prepza/actions/runs/43570716644). The release job passed 99 PostgreSQL tests, Shop buyer/seller/admin, B2B, responsive phone/tablet, online/offline Study Hub and generated-artifact replay; the backup job passed populated-database upgrade and PostgreSQL 17 restore. StudyHub Library Flow was skipped by path condition and is not counted as a pass.

Current sizes are App.tsx 2,780 lines and app.py 8,791 lines. The next frontend boundary is PublishLibrary, but its active prebuild transformer still targets App.tsx. Retarget that transformer and add preservation/idempotency tests before moving the screen. Remaining backend route groups and external release blockers mean Prepza is not launch-ready.


## 15 November 2026 — ambassador route extraction (pending exact-head verification)

The latest pre-extraction candidate was `b24d583f054f056161c714a15d558406672acb4d`. Its Frontend Build [43686512095](https://github.com/apexstudying-cmd/prepza/actions/runs/43686512095), Release Browser [43686511971](https://github.com/apexstudying-cmd/prepza/actions/runs/43686511971) and PostgreSQL Backup Restore [43686511937](https://github.com/apexstudying-cmd/prepza/actions/runs/43686511937) passed; 17 triggered workflows succeeded and StudyHub Library Flow [43686511919](https://github.com/apexstudying-cmd/prepza/actions/runs/43686511919) was skipped by path conditions.

The next bounded backend slice moves only the student-facing `/ambassador/*` handlers into `ambassador_routes.py`. The referral settings/tier/code-generation helpers stay in `app.py` because other lifecycle hooks use them. The app registers the new module where the old route decorators were, preserving route order. Existing PostgreSQL QA coverage remains; a new route-registry contract checks all seven routes, HTTP methods, 5-per-hour limits and CSRF coverage. This new extraction is **NOT_TESTED** pending CI on its own head; no behavior or frontend UI change is intended.


## 2026-11-16 — Create menu boundary and source-ownership correction (PR #79)

The active `CreateModal` route was the next small frontend screen still embedded in `App.tsx`. It is not an unmounted legacy declaration: the existing bottom-navigation Create route dispatches to it, and the existing group-create and share-opportunity flows return to `create-modal`. I moved the existing component to `frontend/src/screens/create/CreateModalScreen.tsx` and kept App.tsx as the route/state owner.

The move is deliberately mechanical. The original component body compares byte-for-byte with the extracted body after normalizing only the `export default` declaration. It keeps the same four menu options (Upload Document, Publish to Prepza Library, Create Group, Share Opportunity), icon artwork, descriptions, CORE badge, navy/gold and theme-token styling, scroll behavior, close-to-Home action and exact destination routes. No navigation IDs, Home Quick Actions, bottom-nav rules or other screens were changed.

The extraction exposed a stale ownership assertion: `test_settings_screen_is_owned_by_its_feature_module` required App.tsx to import Pill, although the Settings module already imports Pill from its own UI dependency. The App import existed only because CreateModal also used Pill. I moved that import with the Create screen and corrected the test to assert the real ownership in `SettingsScreen.tsx`, rather than retaining an unused import solely to satisfy a textual assumption.

On exact code head `38e656e6670bbafcc5f22233210c8f3183e22269`, Frontend Build [43819731996](https://github.com/apexstudying-cmd/prepza/actions/runs/43819731996) passed 190 source/transform/module contracts, 5 offline Library tests, audits, TypeScript, service-worker validation and production build. PostgreSQL Backup Restore [43819732082](https://github.com/apexstudying-cmd/prepza/actions/runs/43819732082) passed both existing-database preservation and custom restore jobs; Study Hub Runtime [43819732154](https://github.com/apexstudying-cmd/prepza/actions/runs/43819732154) passed. Release Browser [43819732136](https://github.com/apexstudying-cmd/prepza/actions/runs/43819732136) completed PASS on the exact same SHA. It passed production-image/migration/ledger, responsive phone/tablet, Shop buyer/seller/admin, B2B browser-to-ledger, **100 PostgreSQL QA tests**, online/offline Study Hub lifecycle and generated-artifact replay, screenshot upload and cleanup. The offline replay verified cached podcast audio Blob, multiple documents and generated materials surviving reload, all four artifact types reopening offline across three documents, and zero generation POSTs. Screenshot artifact [14204415875](https://github.com/apexstudying-cmd/prepza/actions/runs/43819732136/artifacts/14204415875) contains 17 images.

The earlier 15 November ambassador route extraction is also no longer pending: the exact candidate `76c5508514e9fdd4e396c600a5566dc4ff07a257` passed its triggered workflow set, including Release Browser [43817434101](https://github.com/apexstudying-cmd/prepza/actions/runs/43817434101) and PostgreSQL Backup Restore [43817434005](https://github.com/apexstudying-cmd/prepza/actions/runs/43817434005). The current PR branch now contains that route extraction plus the CreateModal screen boundary. PR #79 remains draft and release remains BLOCKED.


## 2026-11-16 — Active route reachability after CreateModal extraction

The App.tsx route-switch audit found one remaining inline route component: `EduUploadForm`. It is 34 lines and still belongs to the supported `Screen` union, the route switch and the BottomNav home grouping. There is no current `setScreen('edu-upload-form')` call site, but the navigation hook restores the previous `screenStack` from sessionStorage; an older stack can therefore still restore this screen. Treat it as compatibility-reachable and move the existing component unchanged with a typed `TopBar` prop rather than deleting or rewriting it. Its only local state is the selected content type, and its submit action continues to the existing Upload route.

`DocumentStudyScreen` is not a candidate: no route case renders it. The active `document-study` route renders `DocumentStudyHubScreen`. Leave the legacy declaration untouched rather than extracting dead code.


## 17 November 2026 — EduUploadForm compatibility route extraction (PR #79)

The active route scan left one inline component in the App switch: `EduUploadForm`. It is not safe to delete as dead code because the legacy route remains in the Screen union, BottomNav's Home grouping and the sessionStorage-persisted navigation stack. I moved only that component into `frontend/src/screens/upload/EduUploadFormScreen.tsx`; App still owns navigation and injects the existing TopBar.

The component body compares byte-for-byte with its previous App.tsx implementation after ignoring only trailing blank lines. The six content-type choices, local selected-type state, title/course/university fields, exact styling, back action and `setScreen('upload')` action are preserved. The route ID and five bottom-navigation items are unchanged. App.tsx is 2,066 lines. The unmounted `DocumentStudyScreen` declaration was deliberately left alone.

The first candidate `4ed0420c1a8067009d2d2f8a636f82a99d92f486` failed Frontend Build, Study Navigation, Prepza Control API and Student Frontend checks because the component-removal offsets were calculated before inserting the new import; this truncated the adjacent section. The new test also called `.read_text()` on `NAVIGATION`, which the test module had already loaded as a string. The failure was not suppressed: I re-fetched the unmodified parent App.tsx, performed the full component removal before adding the import, corrected the test to use the existing source string, and added guards for the adjacent DOC READY/DOC_CACHE boundary. The corrected candidate is `4a5cfc10b4e20e308436f5f64f9bbf235be0f243`.

On the corrected exact code head:
- Frontend Build [44031976544](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976544): 192 source/transform/module tests, 5 offline Library tests, wiring/schema audits, TypeScript, service-worker validation and production Vite build all PASS.
- Study navigation [44031976676](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976676), Student Frontend [44031976482](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976482), Student Contract [44031976573](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976573), Prepza Control API [44031976726](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976726), Admin Route [44031976659](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976659), Backend Shared Extension [44031976581](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976581), Academic Catalog [44031976639](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976639), B2B [44031976604](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976604), E2EE Security [44031976609](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976609), E2EE Chat [44031976565](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976565), AI Economics [44031976706](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976706), AI Generation [44031976749](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976749), Kokoro [44031976585](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976585) and Study Hub Runtime [44031976653](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976653): PASS.
- Release Browser [44031976661](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976661): PASS, including responsive phone/tablet, Shop buyer/seller/admin, B2B browser-to-ledger, 100/100 PostgreSQL QA, offline Study Hub/artifact replay and cleanup.
- PostgreSQL Backup Restore [44031976660](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976660): PASS, both existing-database preservation and custom-format restore jobs.
- Seventeen triggered workflows succeeded; StudyHub Library Flow [44031976586](https://github.com/apexstudying-cmd/prepza/actions/runs/44031976586) was skipped by its path condition.

The next architecture task is backend characterization, not another frontend screen rewrite. `app.py` still owns `/payment-history`, `/payment/paystack/callback`, `/payment/paystack/webhook`, `/subscription/plans`, `/subscription/status` and `/subscription/upgrade`. Map exact imports, helper return values, registration order, rate-limit/CSRF/auth decorators, response payloads and route coverage against `route_registry.py` and `student_subscription_billing.py` before deciding which smallest route family can move safely. Keep the existing student billing module and all payment/idempotency behavior intact.


## 2026-11-17 — Student subscription route ownership

The next safe backend boundary was the three student-facing plan/status/upgrade routes, not the Paystack webhook or the subscription lifecycle service. The route bodies depended on a small, explicit set of existing owners: the Flask app/DB, User and Payment models, the existing session-aware limiter and CSRF decorator, `get_user_subscription_status`, `create_paystack_transaction`, and the existing `_student_order_helpers` mapping. Those dependencies are injected through `route_registry.py`; the new module does not import the Flask entry point.

The extraction deliberately left `student_subscription_billing.py` in charge of refunds, recurring charges, subscription webhooks and lifecycle policy. It also left payment verification and the shared Paystack webhook in `app.py`, because that webhook dispatches charge, subscription, refund and ambassador-transfer events and is therefore a higher-risk boundary. The three moved routes are still registered where their original block was, before the ambassador routes.

The new route contracts exercise the real Flask route map with mocked dependencies. They protect the 1-per-20-second upgrade limit, CSRF decorator, public plan list, manual session auth, existing response fields, pending-checkout recovery, Paystack initializer arguments, payment/order snapshot and failure responses. This is safer than asserting only that route strings moved to another file.

On code head `f42d447ddde2c5c72100884f83c2358c6e163535`, Backend Shared Extension Contract [44035476830](https://github.com/apexstudying-cmd/prepza/actions/runs/44035476830), Frontend Build [44035476389](https://github.com/apexstudying-cmd/prepza/actions/runs/44035476389), and PostgreSQL Backup Restore [44035476520](https://github.com/apexstudying-cmd/prepza/actions/runs/44035476520) passed. Release Browser [44035476605](https://github.com/apexstudying-cmd/prepza/actions/runs/44035476605) was still running at this update. The next route map should focus on `/payment-history` and the shared Paystack callback/webhook, with exact event dispatch, signature rejection, provider retry, duplicate-delivery idempotency and ambassador transfer handling protected before any move.

## 17 November 2026 — exact-head subscription candidate regression completed

The exact PR #79 head `33024391a7f230704cc74ce338905e13159db313` has completed its previously pending full verification:
- Release Browser/Cross-System Regression [44035945337](https://github.com/apexstudying-cmd/prepza/actions/runs/44035945337): PASS.
- Frontend Build [44035945354](https://github.com/apexstudying-cmd/prepza/actions/runs/44035945354): PASS.
- Backend Shared Extension Contract [44035945449](https://github.com/apexstudying-cmd/prepza/actions/runs/44035945449): PASS.
- PostgreSQL Backup Restore [44035945370](https://github.com/apexstudying-cmd/prepza/actions/runs/44035945370): PASS, both existing-database upgrade/data preservation and custom-format restore jobs.
- Workflow inventory: 17 triggered workflows succeeded; StudyHub Library Flow [44035945281](https://github.com/apexstudying-cmd/prepza/actions/runs/44035945281) was SKIPPED by path condition and is not counted as a pass.

This closes the pending automated migration, responsive/cross-system regression and exact-head CI evidence for the student-subscription route extraction. It does not close live-provider verification, retrieval/index/citation review, external monitoring/request-ID, independent B2B viewability, human Home/PWA sign-off or deployment authorization. Overall release remains BLOCKED; PR #79 remains draft and unmerged.

## 18 November 2026 — student payment-history route extraction and exact-head regression

The /payment-history handler was a small, isolated route boundary after the subscription plan/status/upgrade extraction. It only needs the Payment model and the existing session. Its body was moved in behavior to student_payment_history_routes.py, registered at the original location through route_registry.py; no payment lifecycle, verification, callback or webhook service moved. The test verifies anonymous 401, GET path/endpoint, user-scoped subscription/add-on filter, descending creation time, response field compatibility, and exclusion of a legacy content payment and another user's record. Registry forwarding is explicit. The launch wiring audit and backend CI compile/test lists now include this owner.

Exact code head 5cd6338a8435233d0480a1b6449a102f4786cdcc:
- Backend Shared Extension Contract [44255257558](https://github.com/apexstudying-cmd/prepza/actions/runs/44255257558): 94 passed.
- Frontend Build [44255257473](https://github.com/apexstudying-cmd/prepza/actions/runs/44255257473): 192 source/module + 5 offline Library tests; TypeScript, production build and launch wiring passed.
- Release Browser [44255257490](https://github.com/apexstudying-cmd/prepza/actions/runs/44255257490): 100 PostgreSQL QA tests, responsive checks, Shop buyer/seller/admin, B2B and Study Hub offline/artifact replay passed.
- PostgreSQL Backup Restore [44255257455](https://github.com/apexstudying-cmd/prepza/actions/runs/44255257455): existing-db upgrade/data preservation and custom-format backup/restore passed.
- 17 workflows succeeded; StudyHub Library Flow [44255257439](https://github.com/apexstudying-cmd/prepza/actions/runs/44255257439) skipped by path condition.

The local clone/test environment still has DNS failure and Flask is not installed, so no local pytest run is claimed; the exact-code-head CI above executed the tests. PR #79 remains draft/unmerged and release remains BLOCKED. Next, characterize the shared Paystack callback/webhook without live provider calls before any extraction.

## 19 November 2026 — subscription billing truncation found and repaired; Shop CSRF failure remains

The current `student_subscription_billing.py` ended in the middle of `register_student_subscription_billing`. Its return mapping was absent, so the app assigned `None` to `_student_subscription_billing`. The original tail also contained the refund-request, cancellation and admin-refund routes. Git history identifies the truncation in the 26 September 2026 handler-boundary change; the pre-truncation tail was restored from `a86b1fc90c1d73b57e345100c13e11250e66d6fa` while retaining current schema ownership and race-safe upsert changes. The new regression in `tests/test_local_qa_real_world.py` covers registration and subscription/refund/recurring dispatch, but has not executed on the latest head because Release Browser failed earlier in the Shop browser step.

Exact candidate `e094830e323e9993c2b2dbef6844f9105a4b5523`: Frontend Build 44472584288, Backend Shared Extension Contract 44472584299, Student Contract Validation 44472584308, Admin Route Contract 44472584408 and PostgreSQL Backup Restore 44472584319 PASS. Release Browser 44472584583 FAIL: phone/tablet responsive checks pass, but the buyer's first in-app seller message POST receives 403 `Missing or invalid CSRF token`. ChatDetail itself loaded the conversation. The browser script then stops, so seller/admin, B2B, full PostgreSQL QA and offline/artifact checks are SKIPPED. This failure must not be hidden by weakening CSRF or changing the test to accept 403.

Separate webhook-transfer gap discovered during characterization: `app.py` calls `_apply_paystack_transfer_result`; `admin_reconciled_ambassadors.py` calls `initiate_paystack_transfer` and `sync_paystack_transfer_status`. No definitions for these functions were found in the current source tree. Do not infer money-transfer status transitions or implement provider-side payout initiation without recovering the intended contract and using explicitly authorized safe staging. The shared Paystack callback/webhook must remain in place until its complete behavior is characterized.

No local pytest run is claimed. No live provider, refund, payout, production data, deployment, paid service or billable AI/GPU operation was used.

## 19 November 2026 — refund quote/request route ownership corrected; exact-head CI green

### Defect found on the previous candidate

Release Browser run [44474023200](https://github.com/apexstudying-cmd/prepza/actions/runs/44474023200) on documentation head `b379926` got through responsive checks, Shop buyer/seller/admin journeys and B2B browser-to-ledger. Its full disposable PostgreSQL suite then failed one test: `test_student_subscription_billing_registration_and_webhook_dispatch_contract` expected `/subscription/refund-request`, but that route was absent. The exact assertion was at `tests/test_local_qa_real_world.py:2731`; 100 other tests passed.

Source inspection showed the regression was not a brittle path assertion: the refund-request database write body was nested under GET `/subscription/refund-quote`. The GET handler therefore attempted to create a refund request, while the intended POST endpoint (and its CSRF decorator) was missing. The historical pre-truncation implementation confirms GET quote returns only `calculate_refund_quote(...)` and the separate POST route owns the request insert. The earlier buyer-chat 403 on `e094830` was not reproduced in the subsequent Shop browser runs; do not attribute that earlier transient failure to this billing repair.

### Small behavior-preserving repair

Code commit [7d12cbf](https://github.com/apexstudying-cmd/prepza/commit/7d12cbfebbc2bf48f501cb25ad2f3d979aae4631) separates the handlers without changing the refund policy or database write semantics:
- GET `/subscription/refund-quote` returns the quote and performs no write.
- POST `/subscription/refund-request` has the existing `require_csrf` guard, manual session authentication, payment ID/plan validation, active-payment lookup, duplicate guard, same `ON CONFLICT (payment_id) DO UPDATE`, and original 201 response.
- Added `tests/test_student_subscription_billing_contract.py` to protect route methods, GET read-only behavior, anonymous 401, CSRF 403, insert parameters, commit and duplicate 409.
- Updated `.github/workflows/backend-extension-contract.yml` so the lifecycle module is compiled and the new contract runs in focused backend CI.
- No frontend/UI, navigation, pricing, subscription policy, provider call, payment, refund, payout, production data or deployment change.

### Exact code-head evidence

- Backend Shared Extension Contract [44475284636](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284636): **96 passed**.
- Frontend Build [44475284756](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284756): **192 source/module + 5 offline Library tests passed**, TypeScript and Vite production build passed; AdminSection boundary tests are in this suite.
- Release Browser [44475284585](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284585): **101 passed, 0 failed**. Responsive phone/tablet passed; Shop buyer browse/detail/save/report/ChatDetail/in-app message, seller listing/pause/sold, admin moderation/payment review passed; B2B browser-to-ledger passed; Study Hub visibility/inactivity/podcast/back/offline/reconnect and all 12 generated-material plus podcast Blob replays passed with zero generation POSTs during offline replay.
- PostgreSQL Backup Restore [44475284651](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284651): both existing-database upgrade/data preservation and custom-format backup/restore passed. Existing document/material rows, current Alembic revision, Shop schema/payment-review fields, restored sentinel/table count and app smoke requests were verified.
- AI Economics [44475284794](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284794): 81 passed. E2EE Security [44475284746](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284746): 16 passed. The other triggered workflows also passed.
- Inventory: 17 triggered workflows succeeded; StudyHub Library Flow [44475284566](https://github.com/apexstudying-cmd/prepza/actions/runs/44475284566) was skipped by path condition.

### Still open

The exact-head regression for this repair is green, but PR #79 is not ready to merge and the architecture refactor is not complete. The shared Paystack callback/webhook must be characterized before extraction. `app.py` calls `_apply_paystack_transfer_result`; `admin_reconciled_ambassadors.py` calls `initiate_paystack_transfer` and `sync_paystack_transfer_status`; no definitions were found in the current source tree. Recover their intended behavior from Git history and mocks before making any transfer-state change. Do not initiate live payouts. Shop's browser journeys pass, but Paystack sandbox/R2 provider operations remain NOT_TESTED. B2B independent dwell verification, retrieval/index/citation review, external monitoring/request-ID delivery, human Home/PWA sign-off and deployment authorization remain open. Release remains BLOCKED.


## 2026-11-19 — ambassador transfer helpers: history check and mocked boundary test

The existing admin payout routes and shared Paystack webhook reference three names that have no production definitions in the current source tree: `initiate_paystack_transfer`, `sync_paystack_transfer_status` and `_apply_paystack_transfer_result`.

I checked the file history rather than filling these names from assumptions. Commit [54108e7](https://github.com/apexstudying-cmd/prepza/commit/54108e732958c2907dab28b97082d9ba0717965c) introduced `admin_reconciled_ambassadors.py`; its parent was `a478144028dac084fd21d6fbdb047be29f7702f2`. At that parent, `app.py` already called `_apply_paystack_transfer_result` from the webhook but contained no definition for it or the initiate/sync helpers. The current tree still contains only call sites. No older implementation was recovered from the file history checked in this run.

The model comments establish that a Paystack recipient code is created once and reused, and that a merchant reference is used by transfer verification/webhook lookup. They do not define what to do with a failed or reversed transfer, how a retry is made safe, or how referrals remain reserved/released. Those money-state transitions cannot be inferred safely.

Commit [19a4c73](https://github.com/apexstudying-cmd/prepza/commit/19a4c7376bfa775b42c109ab3444683b3f0f1615) adds `test_ambassador_transfer_routes_delegate_to_mocked_provider_boundary`. It injects test-only mocks and verifies admin approve/sync call signatures plus signed success/failed/reversed webhook dispatch. The fake apply handler intentionally does not mutate payout state. This is a characterization of the route boundary, not an implementation or provider verification.

Exact-head Release Browser [44479377175](https://github.com/apexstudying-cmd/prepza/actions/runs/44479377175) passed all stages, including **102 PostgreSQL tests, 0 failures**, responsive phone/tablet, Shop buyer/seller/admin, B2B browser-to-ledger and offline/generated-artifact replay. Backend Shared Extension [44479377130](https://github.com/apexstudying-cmd/prepza/actions/runs/44479377130) passed 96 tests; Frontend Build [44479377187](https://github.com/apexstudying-cmd/prepza/actions/runs/44479377187) passed 192 source/module + 5 offline Library tests, TypeScript and production build; Backup Restore [44479377074](https://github.com/apexstudying-cmd/prepza/actions/runs/44479377074) passed existing-database upgrade and custom restore. Seventeen triggered workflows succeeded; StudyHub Library Flow was skipped.

**Status:** mocked delegation PASS; actual transfer implementation and all provider-side payout behavior NOT_TESTED. Do not add transfer state transitions, run a live payout, or extract the shared webhook as though this dependency were resolved. No production data, UI, provider, live payment, payout or deployment was touched.


## 20 November 2026 — moving the audit-log reader without moving its authority

The admin audit-log GET handler was a useful next extraction because it reads an existing model and delegates authorization to the established persisted-role guard; it does not own a payment, moderation or write transition. The module `admin_audit_routes.py` therefore receives `db`, `AuditLog`, `User` and the original `require_admin` function as explicit dependencies. It does not import `app.py`, create its own extension, or duplicate authorization logic.

The registration call stays exactly where the old decorator registered the route: after `log_admin_action` and before control/admin route registration. The endpoint name, GET method, filters, day-window clamp, descending created-at sort, 50-row pagination, actor lookup, JSON parsing fallback and response payload were moved as-is. The audit-writing helper remains separate and retains its existing transaction behavior.

The new route contract uses real Flask request handling and SQLite tables to verify 401/403/allowed access, filters, ordering, page two, and JSON/string detail serialization. A registry test checks the explicit dependency tuple and registration order. The backend workflow includes both files in compilation/test coverage and watches the new paths on PRs and main pushes.

### Test-fixture correction, not a production ordering change

The first exact CI attempt on `8edc15c` failed because the fixture inserted a second audit row with the same timestamp as the newest row. SQL only guarantees the requested descending timestamp ordering; it does not promise an order among equal timestamps. I corrected the fixture to use unique timestamps and asserted the second page contains the expected older entries. I did **not** add an ID tie-breaker to production code, because that would change behavior beyond the extraction. The corrected exact head passes.

### Exact-head evidence — a5d17da6478333803966f263669db44d156d9c82

- Backend Shared Extension [44686577859](https://github.com/apexstudying-cmd/prepza/actions/runs/44686577859): **100 passed, 6 warnings**.
- Frontend Build [44686577881](https://github.com/apexstudying-cmd/prepza/actions/runs/44686577881): **192 source/module + 5 offline Library tests passed**, TypeScript and Vite production build passed.
- Release Browser [44686577870](https://github.com/apexstudying-cmd/prepza/actions/runs/44686577870): **102 PostgreSQL QA tests passed, 0 failed**; responsive phone/tablet, Shop buyer/seller/admin, B2B browser-to-ledger, Study Hub offline lifecycle and generated-material/podcast replay passed. The suite emitted 3,557 warnings, mostly existing deprecation warnings; these are not test failures. Screenshot artifact 14606388788 was uploaded.
- PostgreSQL Backup Restore [44686577998](https://github.com/apexstudying-cmd/prepza/actions/runs/44686577998): both existing-database upgrade/data preservation and custom-format restore passed.
- Seventeen triggered workflows succeeded; StudyHub Library Flow [44686577858](https://github.com/apexstudying-cmd/prepza/actions/runs/44686577858) was skipped by its path condition.

The code extraction changes no UI, API contract, role policy, model schema, business rule or provider behavior. The route boundary is now covered. The shared Paystack callback/webhook and missing ambassador transfer helpers remain unresolved; do not invent money-state transitions or initiate live payouts. Retrieval/index/citation accuracy, independent B2B dwell verification, external monitoring, human Home/PWA sign-off and deployment readiness remain open. Release stays BLOCKED.


## 20 November 2026 — architecture tests should follow the owning module

The latest main commit was a test-only fix: after the Library screen extraction, the shared `library.ts` helper is imported by `LibraryScreen.tsx`, not `App.tsx`. The old module contract still asserted the import in the app shell, so it had become a stale file-ownership assumption. I applied the same correction on PR #79 in [`a48aefc`](https://github.com/apexstudying-cmd/prepza/commit/a48aefc81fa9f3f58d1d0ba9e7a3dbd04285c00e). The test now checks the helper import in the screen that owns it and continues to assert that Library types are absent from `App.tsx`. No production code or UI changed.

Exact application-code/test head `a48aefc81fa9f3f58d1d0ba9e7a3dbd04285c00e`:
- Backend Shared Extension Contract [44688623735](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623735): PASS — 100 tests, 6 warnings.
- Frontend Build [44688623559](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623559): PASS — 192 source/module tests and 5 offline Library tests; TypeScript, production Vite build, screen/offline/calling audits and launch-wiring audit passed.
- Release Browser/Cross-System Regression [44688623523](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623523): PASS — 102 PostgreSQL QA tests, 0 failures; production image, disposable PostgreSQL/Redis, Alembic and controlled migration ledger, phone/tablet responsive checks, Shop buyer/seller/admin journeys, B2B browser-to-ledger, Study Hub offline lifecycle, 12 generated-material replays and podcast audio Blob replay passed. The suite emitted 3,557 warnings, primarily existing deprecations. Screenshot artifact [14607827213](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623523/artifacts/14607827213).
- PostgreSQL Backup Restore Rehearsal [44688623724](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623724): PASS — existing-database upgrade/data preservation and PostgreSQL 17 custom-format backup/restore.
- Admin Route Contract [44688623534](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623534), Study Hub Runtime [44688623671](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623671), E2EE Chat [44688623554](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623554), B2B contract [44688623637](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623637), and the remaining triggered workflows: PASS.
- Workflow inventory: 17 triggered workflows succeeded; StudyHub Library Flow [44688623679](https://github.com/apexstudying-cmd/prepza/actions/runs/44688623679) was SKIPPED by path condition and is not counted as a pass.

The lesson: after an extraction, contract tests should verify the actual owner and injected boundary, not preserve an obsolete source-file location. Keep the app shell as composition root and avoid moving working screen logic simply to satisfy a brittle textual assertion. The shared Paystack webhook remains in `app.py` until its HMAC, verification, retry/idempotency and event-dispatch contracts are characterized.

## 21 November 2026 — characterize the browser callback separately from the webhook

The student browser callback and the server-to-server webhook share Paystack, but they do not have the same risk profile. The callback only performs a best-effort authoritative sync and redirects the SPA; its existing `reference`/ `trxref` precedence, missing-reference behavior and exception fallback can be characterized independently. Added `test_paystack_browser_callback_prefers_reference_then_trxref_and_fails_closed` plus its release-manifest trace. Exact head `d7d1b3225cb1fe1357fb5f63efda6c37bf0b52d8` passed Frontend Build (192 source/module + 5 offline Library tests, TypeScript and production build), Backend Shared Extension (100 tests), Release Browser (111 PostgreSQL tests, 0 failures) and PostgreSQL Backup Restore. Seventeen triggered workflows succeeded; one path-conditioned workflow was skipped.

Do not infer that this makes the webhook safe to extract. The webhook still dispatches subscription/refund and ambassador transfer events; the three transfer helper implementations and money-state transitions remain unresolved. The next safe slice is the browser callback route only, with explicit dependency injection and unchanged behavior. Keep live provider operations disabled until safe staging credentials and authorization are verified.


## 22 November 2026 — stale-CSRF browser fixture ordering

The Shop browser failure on `9042e7b` was caused by the test harness itself. Its init script created `window.__prepzaTestStaleChatPostOverrides = 0`, then incremented that counter only when a matching POST was intercepted. The assertion mistakenly read `__prepzaTestStaleCsrfOverrides` and expected one before the test had armed the conversation ID or clicked Send. That assertion could never pass. The correction in [2627b210](https://github.com/apexstudying-cmd/prepza/commit/2627b21020b2841fc9ab8974ac6fca0581ad624b) checks the correct counter is zero before sending. The later assertion still requires exactly one override and the observed request statuses `[403, successfulStatus]`; it does not remove the stale-CSRF regression.

The production ChatDetail recovery is intentionally narrow: only a 403 whose error message identifies CSRF causes one `/me` refresh and one retry. Do not broaden this to all 403 responses, because membership and authorization failures must remain terminal. On exact head `2627b21020b2841fc9ab8974ac6fca0581ad624b`, the Shop buyer journey passed the forced stale-token 403/retry path; seller and admin journeys also passed. Full Release Browser passed 111 PostgreSQL tests (0 failures), responsive phone/tablet, B2B browser-to-ledger and offline generated-material/podcast replay. Frontend Build passed 192 source/module + 5 offline Library tests, TypeScript and production build; Backend Shared Extension passed 102 tests; populated-database upgrade and PostgreSQL 17 backup/restore passed. Seventeen triggered workflows succeeded and one path-conditioned workflow was skipped.

No UI, styling, navigation, Shop business rule, provider behavior, live payment, payout, production data or deployment was changed in this correction. Release remains BLOCKED by the remaining external-provider, retrieval/citation, monitoring, B2B viewability, human Home/PWA and deployment gates.


## 23 November 2026 — keep E2EE key-backup routes with the key-management boundary

The two existing `/keys/backup` handlers were a small, cohesive route group that still lived in the Flask composition root. I moved their existing bodies into `e2ee_key_backup_routes.py` and added a narrow registry function. The app calls that registry at the exact former decorator location, rather than moving route registration to the later E2EE chat bootstrap. This preserves relative registration order.

Dependencies are explicit: the existing SQLAlchemy extension, `UserKey` model and same `require_csrf` decorator. The handlers retain their original endpoint names, methods, session-only account lookup, POST guard, ciphertext and salt limits, exact error JSON, commit and download payload. No schema, frontend crypto, UI, API contract or authorization policy changed. Legacy public-key helper functions remain untouched.

Regression evidence on exact code/test head [a7ef491](https://github.com/apexstudying-cmd/prepza/commit/a7ef49122a69da11aec0db1ad42acbb3dd9f0785): Backend Shared Extension [45123976442](https://github.com/apexstudying-cmd/prepza/actions/runs/45123976442) passed 106 tests (13 warnings); E2EE Chat Validation [45123976473](https://github.com/apexstudying-cmd/prepza/actions/runs/45123976473) passed 16 tests (7 warnings); E2EE Security Regression [45123976542](https://github.com/apexstudying-cmd/prepza/actions/runs/45123976542) passed; Frontend Build [45123976511](https://github.com/apexstudying-cmd/prepza/actions/runs/45123976511) passed 192 source/module + 5 offline Library tests, TypeScript and production build; Release Browser [45123976603](https://github.com/apexstudying-cmd/prepza/actions/runs/45123976603) passed 111 PostgreSQL QA tests (0 failures), responsive, Shop, B2B and offline/artifact journeys; PostgreSQL Backup Restore [45123976525](https://github.com/apexstudying-cmd/prepza/actions/runs/45123976525) passed. Seventeen triggered workflows succeeded and one path-conditioned workflow was skipped.

The move reduced `app.py` from 5,789 to 5,715 lines and removed two inline route decorators; the frontend app shell remains 2,066 lines. This is an architecture-only extraction, not a release sign-off. Keep the shared Paystack webhook inline until the missing ambassador transfer helpers and failure/reversal/idempotency money-state semantics are recovered or explicitly specified. Continue next with dependency mapping for document/generation and base-chat routes.


## 24 November 2026 — keep the base-chat read routes separate from message writes

The base-chat read path had a small cohesive boundary: GET conversation detail and GET paginated message history. I moved only those two existing handlers into `chat_read_routes.py`. The route module owns the HTTP handlers, while `app.py` keeps ownership of the shared membership guard and serializers. This avoids moving helpers that are also used by message writes, attachment handling and other chat features. `route_registry.py` makes the dependencies visible, and `app.py` calls the registrar immediately after `create_chat` so route registration order is preserved.

The message-history contract is subtle: the database query orders by `created_at DESC, id DESC`, applies optional `before_id`, limits to `CHAT_PAGE_SIZE` (50), then reverses the selected rows for chronological response order. The extraction preserves that exact sequence. It also retains the same session-based 401, membership/pending-request guard and 404 behavior. Four Flask tests now verify the route map, auth, membership guard, payload serialization, `before_id`, ordering, limit, dependency forwarding and original registration position. Backend Shared Extension passed 110 tests (13 warnings) on exact code head `9afc1eee`; Frontend Build passed 192 source/module + 5 offline Library tests, TypeScript and production build; E2EE Chat, E2EE Security and PostgreSQL Backup Restore also passed. The Release Browser exact-head run was still IN_PROGRESS at documentation time, so full cross-system regression remains pending rather than assumed.

The lesson: do not extract all of chat just because its routes are adjacent. Read handlers can move with explicit guards/serializers while write paths remain in the composition root until their transaction, CSRF, event-order, attachment and E2EE dependencies are mapped. Preserve the current UI and API. Next map document/generation service boundaries and add permission/index/citation regression contracts before extraction.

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


## 2026-12-17 — current PR-head reconciliation

2026-12-17: Live GitHub verification on exact PR #79 head 3027161e3ba592127ef8803ac61e836dd7c06c58. Pull-request workflow inventory: 18 completed runs; 17 success, 1 skipped (StudyHub Library Flow path condition), 0 failures, 0 in progress. PASS runs: AI economics validation https://github.com/apexstudying-cmd/prepza/actions/runs/49795073630; Student contract validation https://github.com/apexstudying-cmd/prepza/actions/runs/49795073604; E2EE Security Regression https://github.com/apexstudying-cmd/prepza/actions/runs/49795073582; B2B contract validation https://github.com/apexstudying-cmd/prepza/actions/runs/49795073673; Release Browser and Cross-System Regression https://github.com/apexstudying-cmd/prepza/actions/runs/49795073670; AI generation architecture https://github.com/apexstudying-cmd/prepza/actions/runs/49795073701; Prepza control API https://github.com/apexstudying-cmd/prepza/actions/runs/49795073777; Study navigation polish https://github.com/apexstudying-cmd/prepza/actions/runs/49795073566; Student Frontend Contract https://github.com/apexstudying-cmd/prepza/actions/runs/49795073640; PostgreSQL Backup Restore Rehearsal https://github.com/apexstudying-cmd/prepza/actions/runs/49795074380; Frontend Build https://github.com/apexstudying-cmd/prepza/actions/runs/49795073570; Study Hub Runtime Regression https://github.com/apexstudying-cmd/prepza/actions/runs/49795073793; E2EE Chat Validation https://github.com/apexstudying-cmd/prepza/actions/runs/49795073655; Kokoro GPU worker validation https://github.com/apexstudying-cmd/prepza/actions/runs/49795073564; Admin Route Contract https://github.com/apexstudying-cmd/prepza/actions/runs/49795073573; Backend Academic Catalog Route Contract https://github.com/apexstudying-cmd/prepza/actions/runs/49795073619; Backend Shared Extension Contract https://github.com/apexstudying-cmd/prepza/actions/runs/49795073741. StudyHub Library Flow https://github.com/apexstudying-cmd/prepza/actions/runs/49795073742 was SKIPPED, not PASS. PR #79 remains the sole open PR, draft and unmerged, targeting main at 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3. No local test command was run in this evidence reconciliation; this is GitHub Actions evidence only. Architecture remains IN_PROGRESS and release remains BLOCKED. No production data, live provider transaction, payout, paid service, merge or deployment occurred.

The architecture map was also re-read at this head. Remaining base-chat request extraction is still gated on runtime registration-order/dependency-forwarding and authorization coverage. Paystack ambassador-transfer helper definitions and state semantics remain absent; do not invent them.


## 2026-12-18 — exact live PR-head verification and release-ledger reconciliation

2026-12-18: Live GitHub verification on exact PR #79 head 3b88e6b80557a7d9d79abde20131adffacf17981. Pull-request workflow inventory: 18 completed runs; 17 success, 1 skipped (StudyHub Library Flow path condition), 0 failures, 0 in progress. PASS run links: Release Browser and Cross-System Regression https://github.com/apexstudying-cmd/prepza/actions/runs/50050003945; Prepza control API https://github.com/apexstudying-cmd/prepza/actions/runs/50050003905; AI generation architecture https://github.com/apexstudying-cmd/prepza/actions/runs/50050004051; PostgreSQL Backup Restore Rehearsal https://github.com/apexstudying-cmd/prepza/actions/runs/50050003950; Frontend Build https://github.com/apexstudying-cmd/prepza/actions/runs/50050003895; Study Hub Runtime Regression https://github.com/apexstudying-cmd/prepza/actions/runs/50050003844; Backend Academic Catalog Route Contract https://github.com/apexstudying-cmd/prepza/actions/runs/50050003938; Admin Route Contract https://github.com/apexstudying-cmd/prepza/actions/runs/50050003971; Kokoro GPU worker validation https://github.com/apexstudying-cmd/prepza/actions/runs/50050003935; E2EE Security Regression https://github.com/apexstudying-cmd/prepza/actions/runs/50050003847; Backend Shared Extension Contract https://github.com/apexstudying-cmd/prepza/actions/runs/50050003941; Student contract validation https://github.com/apexstudying-cmd/prepza/actions/runs/50050003891; AI economics validation https://github.com/apexstudying-cmd/prepza/actions/runs/50050003900; Student Frontend Contract https://github.com/apexstudying-cmd/prepza/actions/runs/50050003936; Study navigation polish https://github.com/apexstudying-cmd/prepza/actions/runs/50050003980; B2B contract validation https://github.com/apexstudying-cmd/prepza/actions/runs/50050004008; E2EE Chat Validation https://github.com/apexstudying-cmd/prepza/actions/runs/50050004226. StudyHub Library Flow https://github.com/apexstudying-cmd/prepza/actions/runs/50050004035 was SKIPPED, not PASS. PR #79 is the sole open PR, draft and unmerged, targeting main at 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3. The six commits after previously documented code/test head 3027161 are documentation-only; compare confirms only qa/release_status.json, docs/NEXT_STEPS.md, docs/qa/actualtest.md, docs/qa/notes.md and docs/architecture/CHAT_WRITE_EXTRACTION_MAP.md changed. Thus this is exact-head GitHub Actions evidence for a documentation-only descendant, not new application-code test coverage. No local tests were run. Architecture remains IN_PROGRESS and release remains BLOCKED. No production data, live provider transaction, payout, paid service, merge or deployment occurred.

The live PR head advanced six commits beyond the prior 2026-12-17 evidence snapshot. A GitHub compare from 3027161e3ba592127ef8803ac61e836dd7c06c58 to this head confirms all six commits are documentation-only; no application source or tests changed in that interval. The 17 successful workflows therefore provide exact-head CI evidence for the unchanged application code plus its documentation descendant, not additional runtime coverage. No separate local test command was run.

The architecture extraction remains IN_PROGRESS. The PR body still identifies remaining Paystack webhook/transfer characterization, absent ambassador transfer helper definitions and money-state semantics, and remaining document/generation/base-chat boundaries. External provider staging, page-text/index invalidation and human citation review, external monitoring delivery/request-ID propagation, independent B2B viewability, human Shop/Home/PWA sign-off, performance and deployment readiness remain open. Keep PR #79 draft and unmerged. No production or provider operation was performed.


## 2026-12-19 — exact PR-head verification and route-boundary inspection

2026-12-19: Exact PR #79 head 8cc36e62dbae23ee3494fd3ae47e994fec6fc5bb. GitHub pull_request inventory: 18 completed workflows; 17 success, 1 skipped (StudyHub Library Flow path condition), 0 failures, 0 in progress. Release Browser/Cross-System Regression https://github.com/apexstudying-cmd/prepza/actions/runs/50294641606 PASS; Backend Shared Extension Contract https://github.com/apexstudying-cmd/prepza/actions/runs/50294641592 PASS; Frontend Build (TypeScript, source-transform/module contracts, production Vite build and audits) https://github.com/apexstudying-cmd/prepza/actions/runs/50294641678 PASS; PostgreSQL Backup Restore Rehearsal https://github.com/apexstudying-cmd/prepza/actions/runs/50294641764 PASS (existing-database upgrade/data preservation and PostgreSQL 17 custom-format backup/restore). Admin Route, Academic Catalog, Student/Frontend contracts, E2EE Chat/Security, B2B, AI generation/economics, Study Hub Runtime, Study navigation, Kokoro worker and Prepza control API also succeeded. StudyHub Library Flow https://github.com/apexstudying-cmd/prepza/actions/runs/50294641598 was SKIPPED, not PASS. This is GitHub Actions evidence for this exact PR head; no local tests were run in this documentation reconciliation. PR #79 remains the sole open PR, draft and unmerged, targeting main at 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3.

The live source inspection confirms route_registry.py has register_chat_read_routes but no base-chat message-request registrar. Existing tests/test_backend_route_registry_contract.py verifies read-route forwarding and other feature registrars; it does not yet prove forwarding/order for GET /message-requests, accept and decline. Existing disposable-PostgreSQL tests characterize recipient-only decline, CSRF rejection, unauthorized participants, deletion and replay. Do not add a fake registrar just to satisfy a test: first define a narrow registrar for the request-list/accept/decline handlers with explicit dependencies and preserve its original registration point in app.py, then test dependency identity and URL-map registration/order against the real Flask app. Keep POST /chats, message sending, E2EE, attachments and realtime separate until their own lifecycle contracts pass.

No application code was changed in this run. Architecture remains IN_PROGRESS; release remains BLOCKED by missing ambassador-transfer implementations/state semantics, provider staging, retrieval/index invalidation and citation review, external monitoring/request-ID propagation, independent B2B viewability, human Shop/Home/PWA sign-off, performance and deployment readiness.



## 2026-12-19 — reversible AI feature kill switch

Added `PREPZA_AI_ENABLED` as a runtime server-side switch. The central AI router rejects requests before provider construction, and both direct OpenAI adapter entry points enforce the same guard. The podcast audio orchestrator does not create/restart audio jobs while disabled, and the Kokoro control API refuses new worker claims with HTTP 503. Ready saved materials and already-ready podcast audio continue to be reusable; already-claimed GPU work may finish. The default is disabled (fail-closed); pytest explicitly enables mocked AI paths. Set `PREPZA_AI_ENABLED=true` only after provider budget and credentials are approved. No hosting environment was changed, and no provider, paid service, GPU, deployment, or production data was used. Focused regression tests were added to `tests/test_ai_observability.py`; exact application-code head `a33b78760022fda9a2e944c27e0665e070852246`: AI economics validation [50488324361](https://github.com/apexstudying-cmd/prepza/actions/runs/50488324361) PASS — 84 focused tests, static provider-policy audit, Python compilation and AI job recovery invariants; Frontend Build [50488324510](https://github.com/apexstudying-cmd/prepza/actions/runs/50488324510) PASS — source/module tests, offline Library tests, TypeScript, service-worker validation and production build; Backend Academic Catalog Route Contract [50488324542](https://github.com/apexstudying-cmd/prepza/actions/runs/50488324542) PASS; Backend Shared Extension Contract [50488324396](https://github.com/apexstudying-cmd/prepza/actions/runs/50488324396) PASS — 116 tests. Study Hub Runtime Regression [50488324423](https://github.com/apexstudying-cmd/prepza/actions/runs/50488324423) and Prepza control API [50488324406](https://github.com/apexstudying-cmd/prepza/actions/runs/50488324406) also PASS. Kokoro GPU Worker Validation [50488324442](https://github.com/apexstudying-cmd/prepza/actions/runs/50488324442) PASS — Python syntax and worker deployment invariants. Release Browser/Cross-System Regression and B2B validation remain in progress; PostgreSQL Backup Restore is queued. E2EE Chat and E2EE Security have since passed. StudyHub Library Flow was skipped by path condition. No local suite was run. See `docs/operations/AI_FEATURE_SWITCH.md`.



## 2026-12-19 — pending message-request route boundary

Application change on PR #79: moved only GET `/message-requests`, POST `/chats/<id>/accept-request` and POST `/chats/<id>/decline-request` from `app.py` into `message_request_routes.py`. The registry passes DB/models, CSRF decorator, display-name serializer, active-participant guard and datetime dependency explicitly. The registration call stays at the original point immediately before GET `/chats`. Existing handler logic, endpoint names, HTTP methods, authorization checks, response payloads and persistence behavior were copied without intentional behavior changes. Chat creation, message sending, E2EE, attachments and realtime remain in their existing owners.

Added registry forwarding/route-map contract tests and added the new module to the Backend Shared Extension workflow's compile/path list. Existing disposable-PostgreSQL tests in `tests/test_local_qa_real_world.py` cover request listing, accept, decline, CSRF, outsider denial, cleanup and replay. New code/test head: `91f819af78b6f876680dbb4ca62a09c4ef7e60f3`; CI workflow execution on that head returned immediate failures across unrelated workflows, and the connector did not expose usable job logs/annotations. A workflow rerun was requested for the Backend Shared Extension job, but it also terminated without accessible logs. Documentation/workflow follow-up head: `8e4d61f9f4b4607c8c62054d7bd8d234e8211fa3`; exact-head workflow inventory still reported immediate failures. Therefore this extraction is **NOT VERIFIED**; do not mark its architecture contract PASS or merge based on this run. No local suite was run because the development laptop is unavailable. No production data, live provider, paid service or deployment was touched.


## 2026-12-20 — message-request extraction and exact-head workflow interruption

Live GitHub state: PR #79 remains the only open PR, draft and unmerged, targeting main at 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3. Current head is 7b05fda056db531141fe6bf971b244952a3d2380. The latest code/test ancestor is 91f819af78b6f876680dbb4ca62a09c4ef7e60f3; the current head commit is documentation-only and records the extraction verification limitation.

Source inspection confirms the narrow extraction is present: message_request_routes.py owns only GET /message-requests, POST /chats/<id>/accept-request and POST /chats/<id>/decline-request. route_registry.py forwards db, Conversation, ConversationParticipant, User, Message, require_csrf, display_name, active_participant and datetime. app.py registers it at the former location before GET /chats. Chat creation, message writes, E2EE, attachments and realtime remain outside. The route-registry contract test verifies dependency identity, methods, paths, endpoints and ordering; the existing disposable-PostgreSQL suite covers request authorization/CSRF/decline lifecycle.

Exact pull_request workflow inventory for 7b05fda: 18 completed workflow records; 17 concluded failure and StudyHub Library Flow was skipped by its path condition. Inspection of Backend Shared Extension, Frontend Build, Release Browser and PostgreSQL Backup Restore job records returned no step list/log URL (steps=null); therefore the failures occurred before accessible test-step evidence. Do not interpret them as 17 code-test failures, but equally do not claim the extraction passed. Exact-head code/test verification is NOT_TESTED; workflow execution is FAILED/UNDIAGNOSED. The previous 8cc36e6 head had 17 successful workflows and one path-conditioned skip, but it predates this extraction and cannot verify it.

No local suite was run because no connected working-tree/runtime is available in this run. Do not merge. Next: restore actionable CI execution or run the focused backend/real-PostgreSQL tests in a working checkout, then rerun full exact-head CI. Architecture remains IN_PROGRESS; release remains BLOCKED. No production/provider/payment/deployment operation occurred.


## 2026-12-22 — current PR-head verification update

2026-12-22: Current PR #79 head d7cece8689e21347d2cc64bd263f9484cbd0dd03 is six documentation-only commits beyond 7b05fda056db531141fe6bf971b244952a3d2380; compare confirms only qa/release_status.json and four documentation files changed. PR #79 is the sole open PR, draft/unmerged, targeting main 7922fa0d27fb275382e9fa4f46bfe4f242acdcf3. Exact pull_request inventory on d7cece: 18 workflows, 17 workflow-level failures, one path-conditioned StudyHub Library Flow skip. GitHub accepted rerun requests for all 17 failed workflow runs; rechecks showed retries also completed as failures. Representative latest-attempt jobs (Frontend Build, Backend Shared Extension, Release Browser, and both PostgreSQL restore jobs) returned no steps/log URL; job-log retrieval returned BlobNotFound/404. This is an Actions execution/diagnostic failure, not evidence that 17 application test suites ran and failed. Test-step results and root cause remain NOT_TESTED/UNDIAGNOSED. Do not claim the message-request extraction passes or merge. Source inspection confirms message_request_routes.py owns GET /message-requests and POST accept/decline, with explicit nine-dependency registration in route_registry.py and registry tests importing the registrar. Chat creation, message writes, E2EE, attachments and realtime remain outside. No local checkout/runtime is available, so no local tests were run. Architecture IN_PROGRESS; release BLOCKED. No provider, production-data, payment, paid-infrastructure, merge or deployment action occurred.


## 2026-12-29 — fresh local database backup verified

The operator ran read-only checks against the running Docker Compose PostgreSQL container `prepza-postgres-1` on the Prepza Windows development computer. The container was healthy and reported database `prepza`, PostgreSQL `17.11`, database size `15 MB`, `112` public base tables, and Alembic revision `20261007_doc_material`. This matches the historical October inventory's 112 local public tables and recorded revision, but does not by itself prove that every student-history record is present or that this is a production database.

A fresh custom-format backup was created outside the repository at `../prepza-current-2026-12-29.dump`, size `472 KB`. `pg_restore --list` exited successfully. This verifies archive readability only; a disposable restore and row/relationship/sequence checks are still required. The source database was not modified. The dump must remain private and must never be committed to GitHub because it may contain student personal data, password hashes and private content.

The current GitHub `main` branch head observed on 2026-12-29 is `7922fa0d27fb275382e9fa4f46bfe4f242acdcf3`. PR #79 remains open and draft, based on that main commit, with head `46679f9530092ac5746c94daf18220a1a0a4c9e7`. Both `main` and the PR branch contain the migration files through `20261030_shared_study_streak`; the local database is still at `20261007_doc_material`. No migration was run, no restore was performed, no AWS resource was created, and no production endpoint was changed.


## 2026-12-29 — local checkout commit identified

The operator reports the Windows working copy is on local branch `main` at commit `f747b0d95a6b81cb2868843093546a97e3d09fb5` (`qa: verify disposable migration revision and tables`). `git status --short` showed one untracked file, `## lets learn python.py`; it must be preserved and not added to the product repository. `python -m alembic heads` reports `20261030_shared_study_streak (head)`, consistent with the four pending migration files present in that checkout. GitHub comparison against remote `main` (`7922fa0d27fb275382e9fa4f46bfe4f242acdcf3`) reports the local commit is 77 commits behind and has no unique commits. Do not pull/reset/checkout until remote tracking state is refreshed and the untracked file is safely preserved. No application code has been changed by this inspection.


## 2026-12-30 — migration and backup rehearsal verified on exact PR head

PR #79 head `74a700e689158e6cbc9e04b88992d48365028628` completed 18 pull_request workflows: 17 PASS, zero FAIL, and one path-conditioned StudyHub Library Flow SKIPPED. The skipped workflow is not counted as a pass.

PostgreSQL Backup Restore Rehearsal [52712171075](https://github.com/apexstudying-cmd/prepza/actions/runs/52712171075) passed both jobs. The existing-database job upgraded disposable PostgreSQL databases seeded at both `20261005` and the operator's current local revision `20261007_doc_material` to Alembic head, then verified preserved document/material fixtures and expected schema/Shop/streak relationships. The backup job created a PostgreSQL 17 custom-format backup, restored it into a separate disposable database, verified schema/data/Alembic state, and smoke-tested the application against the restored data.

This is CI coverage using representative fixtures. It does **not** mean the operator's actual `../prepza-current-2026-12-29.dump` has been restored or that the real local database has been migrated. That private dump remains outside GitHub and must be rehearsed locally against a disposable database before any upgrade of the original. No production data, provider, payment, paid infrastructure, merge or deployment operation occurred.

Next: perform a local disposable restore of the actual dump, compare restored row counts/critical relationships and sequence state, then rehearse the pending migrations through `20261030_shared_study_streak`. Only after that should we rebuild the local app container and run launch-scope smoke tests. Keep PR #79 draft/unmerged and release BLOCKED until remaining deployment, provider, security/operations and human-signoff gates are evidenced.
