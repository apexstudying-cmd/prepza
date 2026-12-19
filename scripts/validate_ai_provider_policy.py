"""Static regression checks for the locked OpenAI-only AI provider policy."""
from pathlib import Path

SOURCE = Path("ai_service.py").read_text(encoding="utf-8")
ENV = Path(".env.example.vps").read_text(encoding="utf-8")
PODCAST_AUDIO = Path("podcast_audio.py").read_text(encoding="utf-8")
KOKORO_CONTROL = Path("kokoro_control.py").read_text(encoding="utf-8")

if "GEMINI_API_KEY" in SOURCE or "gemini:" in SOURCE.lower():
    raise SystemExit("AI provider policy regression: Gemini provider code remains")

if 'if not model.startswith("openai:"):' not in SOURCE:
    raise SystemExit("AI provider policy regression: configured-model provider guard is missing")

if 'os.environ.get("PREPZA_AI_ENABLED", "false")' not in SOURCE:
    raise SystemExit("AI provider policy regression: AI switch must default to disabled")

if "PREPZA_AI_ENABLED=false" not in ENV:
    raise SystemExit("AI provider policy regression: VPS example must keep paid AI disabled")

if "_require_ai_enabled()" not in SOURCE:
    raise SystemExit("AI provider policy regression: central provider guard is missing")

if "ai_service._require_ai_enabled()" not in PODCAST_AUDIO:
    raise SystemExit("AI provider policy regression: podcast audio queue must respect the AI switch")

if "if not ai_service.ai_features_enabled():" not in KOKORO_CONTROL:
    raise SystemExit("AI provider policy regression: Kokoro worker claims must respect the AI switch")

if "OPENAI_API_KEY" not in ENV:
    raise SystemExit("AI provider policy regression: OPENAI_API_KEY is missing from the VPS environment example")

if "GEMINI_API_KEY" in ENV:
    raise SystemExit("AI provider policy regression: GEMINI_API_KEY must not be configured")

print("OpenAI-only AI provider policy passed.")
