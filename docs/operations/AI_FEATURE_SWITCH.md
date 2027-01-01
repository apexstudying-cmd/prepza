# Temporarily disabling paid AI features

Prepza keeps its AI implementation and generated-material records in the repository/database. Do not delete AI modules, migrations, prompts, models, or saved artifacts to pause spending.

## Runtime switch

Set this environment variable on the Flask application service:

```env
PREPZA_AI_ENABLED=false
```

The switch is read at request time. After the host applies the changed environment to each process (usually by restarting the service), requests use the new value; a code redeploy is not required solely to change this variable. Set it on every web replica/process.

The switch fails closed: if the variable is absent, AI remains disabled. This prevents an omitted setting from unexpectedly creating provider spend. Pytest explicitly enables mocked AI paths so the automated suite continues to exercise both enabled and disabled behavior. **To re-enable AI later, the operator must explicitly set `PREPZA_AI_ENABLED=true` in the active hosting environment.** No hosting setting has been changed by this repository commit.

Accepted true values are `1`, `true`, `yes`, and `on` (case-insensitive). Any other value disables AI.

## What the switch blocks

- All new requests through the central OpenAI routing boundary, before provider construction/calls.
- Direct OpenAI adapter calls, as a second server-side guard.
- Creation/restart of podcast audio jobs through the Flask audio orchestration path.
- New claims by the separate Kokoro worker control API, so queued-but-unclaimed GPU jobs remain queued while disabled.

A provider request already sent before the switch takes effect cannot be cancelled and may finish. A podcast job already claimed by a GPU worker may also finish. Stop the worker service as well if immediate termination is required; do not kill it mid-upload unless you accept an incomplete audio job.

## What remains available

- Existing saved summaries, quizzes, flashcards, mind maps, podcast scripts, and ready podcast audio remain stored.
- Existing ready audio/artifacts can still be reused/replayed by their existing read paths.
- Uploads, document reading, Library/Study Hub, offline study, normal chat/E2EE, Shop, account, and other non-AI functions are not intentionally disabled by this switch.

New generation should return a temporary-unavailable response from the provider boundary. The frontend may still show generation entry points until a separate UI availability flag is wired; this switch is a server-side cost/safety boundary, not a UI redesign.

## Re-enabling later

Set `PREPZA_AI_ENABLED=true` on the Flask application service. Do not remove the variable; an absent value is intentionally treated as disabled. Configure and verify the required OpenAI key and, separately, the Kokoro/R2 worker credentials before enabling podcast audio. Run a controlled staging test before enabling this on production. No API keys belong in Git or chat.

## Verification

The AI economics workflow runs focused tests for the central switch, provider adapter guard, existing generation reuse, and surrounding AI economics/retrieval contracts. The switch itself does not prove external provider credentials, live provider behavior, production configuration, or cost limits.
