# Current launch constraint — 2026-12-30 (supersedes the historical Lightsail recommendation below)

The product owner has set a zero/near-zero cash budget for the January pilot. The older USD 24/month Lightsail recommendation below is **not approved** and must not be treated as the current deployment decision. Do not provision Lightsail, EC2, RDS, NAT Gateway, load balancers, paid storage, or any other billable AWS resource without the owner's explicit approval after showing the estimated monthly cost and any free-tier/credit expiry risk.

Current direction: evaluate an AWS Free Tier-eligible minimal deployment only after checking the account's actual eligibility, remaining credits, free-tier expiration and service-specific limits. The reported USD 100 credits have not been independently verified and are not permission to incur ongoing charges. Set billing alerts/budgets before any resource creation. Use Brevo for transactional email in the initial pilot, not SES, until the owner chooses otherwise. AI generation/retrieval and other cost-generating AI features remain out of the January launch scope. Keep student data local until the actual backup has passed a disposable restore/migration rehearsal and a cost-safe target is explicitly approved.

No AWS application resources have been provisioned by this plan. This is a constraint and decision record, not deployment authorization.

---

# Proposed AWS launch architecture for Prepza

## 2026-12-29 — confirmed database source and credit constraint

The product owner confirms that the student-history PostgreSQL database is on their own computer. This supersedes the earlier open question about whether the active database was on a VPS or managed database service. The old Render URL is from an older deployment and must not be treated as the active application/database endpoint.

A USD 100 AWS credit balance is reported by the product owner; the AWS credits API was not available for independent verification. Treat this as a strict credit ceiling, not permission for ongoing charges after credits are exhausted. No AWS application resources have been provisioned and no student data has been migrated.

The historical local backup and Supabase export described in `docs/engineering/LOCAL_SUPABASE_DATA_MIGRATION_WALKTHROUGH.md` are dated October 2026. They must not be assumed to represent the current live local database. Before any transfer, make and verify a fresh PostgreSQL custom-format backup from the current local database, inspect the current Alembic revision and schema, restore to a disposable target, apply reviewed pending migrations there, and verify student-history row counts, relationships and sequences. Keep the source computer/database unchanged until the AWS copy is verified and rollback is possible.

Do not use the bundled Compose PostgreSQL service as production without an explicit data migration: it creates its own empty volume and currently overrides the application `DATABASE_URL`. Any external-database configuration or production endpoint switch must be tested before deployment. Never commit secrets or student data.


**Status:** Proposed decision; no AWS application resources have been provisioned.
**Decision date:** 2026-10-29
**Target:** A small, controlled Kenyan student pilot first—not a claim of broad-production capacity.
**Existing AWS setup:** CLI profile prepza-dev, default application region eu-north-1 (Stockholm), verified as local tooling only.

## Recommendation

Use **Amazon Lightsail Linux VM (4 GB RAM, 2 vCPU, 80 GB SSD, public IPv4 bundle listed at USD 24/month)** as the initial Docker Compose host if the Render deployment is no longer suitable. Build images in GitHub Actions, not on the production VM. Keep the initial topology small and avoid ECS/Fargate, EKS, an Application Load Balancer, and managed Redis until measured traffic justifies their additional cost and operational complexity.

Official pricing is region- and date-dependent; re-check the [Lightsail pricing page](https://aws.amazon.com/lightsail/pricing/) and AWS Pricing Calculator before creating a resource. The USD 24 instance price is only the compute-host baseline; it excludes domain registration, email usage, object storage, backups, AI providers, and other optional services.

### Initial deployment shape

- **Compute:** one Lightsail Linux VM, 4 GB RAM. Run the existing Docker Compose app, realtime service, chat worker and Redis. Do not build Docker images on the production server.
- **Database (migration gate):** the current `docker-compose.vps.yml` defines a local PostgreSQL service and hard-codes the app database URL to that service. Before provisioning, inspect the actual current production DB and decide explicitly whether to retain the existing managed PostgreSQL source of truth or migrate to a new database. If retaining it, update the production Compose/config contract to accept a securely supplied external `DATABASE_URL` and do not start a competing production DB. If migrating, require a verified backup, disposable restore/migration rehearsal, data-preservation checks and a rollback plan first. Never create a second production database or switch endpoints by assumption.
- **Object storage:** retain Cloudflare R2 initially because the repository already has an R2-oriented storage boundary. Do not perform an unplanned S3 migration during the compute move.
- **HTTPS and domain:** attach a Lightsail static IP, point the chosen domain/subdomain at it, and use Caddy or an equivalently maintained reverse proxy for HTTPS and WebSocket forwarding. Public ingress should be limited to ports 80/443; restrict SSH to the operator's current IP. PostgreSQL and Redis must not be exposed publicly.
- **Image delivery:** build/test in GitHub Actions and deploy a pinned image/release. Keep deployment credentials separate from source and never bake secrets into the image.
- **Transactional email:** use Amazon SES only after sender/domain verification, production access out of sandbox, and end-to-end verification-link/password-recovery delivery tests. SES being wired in code is not proof that live delivery works.
- **Payments:** retain Paystack; verify test-mode checkout, signatures, duplicate webhook/idempotency, retries and entitlement transitions before any approved live-payment test.
- **AI and audio:** retain the current OpenAI and configured audio/TTS providers. Add spend/usage limits and controlled tests; do not trigger billable generation/GPU work without explicit approval.
- **Backups:** schedule encrypted database backups using the database provider's supported mechanism and store protected backup copies in S3 if appropriate. Set retention/lifecycle policy and rehearse restoring a backup into a disposable database. A backup that has never been restored is not verified.
- **Monitoring and cost control:** enable Lightsail metrics/alarms for CPU, network and availability; centralize app/realtime/worker logs with rotation; add alarms for app health, database connectivity, queue depth, disk pressure and AI spend where telemetry supports them. Create an AWS Budget and billing alerts before resources are launched.
- **Access/secrets:** use least-privilege IAM, MFA for the AWS console, no root access keys, no committed .env files, and restrictive permissions for server-side secrets.

## Why not ECS/Fargate yet?

ECS/Fargate is a good managed container platform and removes VM maintenance, but it adds more AWS networking/service configuration and can cost more for always-on app + realtime + worker tasks. Lightsail is a better first step for a small team already using Docker Compose. Reconsider ECS/Fargate when scaling, deployment isolation or availability requirements justify the extra baseline spend. See the [AWS container-service decision guide](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/choosing-aws-container-service.html) and [ECS pricing](https://aws.amazon.com/ecs/pricing/).

## Go-live gates (must not be skipped)

1. Confirm the actual production database, current schema/revision and restore point; rehearse migrations against a disposable restored copy.
2. Confirm the exact main commit passes frontend build, backend/contract tests, security tests, and full browser/mobile/offline regression.
3. Verify HTTPS, domain, service-worker/PWA assets, login/signup/email verification, password recovery and account deletion.
4. Verify uploads and object reads/deletes/presigned URLs using non-sensitive test data.
5. Verify Redis restart/reconnect, worker recovery, realtime auth and WebSocket routing through HTTPS.
6. Verify Paystack sandbox/webhook idempotency and SES delivery using safe test credentials; do not use live payment credentials until separately approved.
7. Verify AI quotas/cost limits and configured audio provider in controlled tests.
8. Verify backups, restore, rollback and deployment recovery.
9. Run a progressive load test against the actual staging server and record CPU/RAM, latency, error rates, database connections, Redis queue depth and spend. Begin with a small invited cohort and increase only with evidence.
10. Keep launch blocked if any required gate lacks current, source-linked evidence.

## Explicitly not approved by this document

- Creating or paying for any AWS resources.
- Switching production DNS, database endpoints, object storage or provider credentials.
- Deploying to production, running migrations on a production database, sending live emails to real users, taking live payments, or starting billable AI/GPU jobs.

This is a proposed architecture and checklist, not evidence of a deployed or production-ready system.


## 2026-12-29 — local database backup checkpoint

The operator confirmed the active local Docker Compose PostgreSQL container is `prepza-postgres-1` (healthy). Read-only inspection reported database `prepza`, PostgreSQL `17.11`, size `15 MB`, `112` public tables, and Alembic revision `20261007_doc_material`.

A fresh custom-format backup now exists outside the repository at `../prepza-current-2026-12-29.dump` (472 KB). `pg_restore --list` succeeded. This is archive-readability evidence only; it is not yet a restore rehearsal and does not establish data completeness. The source database was not changed. Do not commit or upload the dump to GitHub; it may contain student data and password hashes.

The observed table count and revision match the historical local inventory. Both current `main` and PR #79 contain migration files through `20261030_shared_study_streak`, so the local DB is behind the code migration head. The exact local working-tree commit still needs to be reported by the operator before deciding which application image/code should be used for the rehearsal. PR #79 remains draft/unmerged. No AWS resource or production endpoint has been changed.


## 2026-12-29 — local checkout freshness gate

The operator's local working copy is on `main` at `f747b0d95a6b81cb2868843093546a97e3d09fb5`; the local Alembic code head is `20261030_shared_study_streak`. One untracked file, `## lets learn python.py`, is present and must be preserved. GitHub comparison indicates this checkout is 77 commits behind remote `main` (`7922fa0d27fb275382e9fa4f46bfe4f242acdcf3`) and has no unique commits. Before using local code for any migration rehearsal or deployment build, refresh remote tracking refs and inspect the branch state; do not reset or overwrite the working tree. No migrations or code changes were made during inspection.
