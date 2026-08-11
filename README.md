# Worldwide TTS Integration

Research + TEN Framework contributions for regional TTS vendors missing from [TEN](https://github.com/TEN-framework/ten-framework) (open-source Convo AI).

## Current target: Aivis (Japan)

Gradium-shaped gap: specialist Japanese realtime TTS.

| Path | Purpose |
| --- | --- |
| [`extensions/aivis_tts_python/`](extensions/aivis_tts_python/) | Draft TEN extension (copy into `ten-framework` PR) |
| [`scripts/smoke_aivis_tts.py`](scripts/smoke_aivis_tts.py) | API smoke test (no TEN runtime) |
| [`docs/AIVIS_API_CONTRACT.md`](docs/AIVIS_API_CONTRACT.md) | Endpoint / auth notes |

### Quick start

```bash
# 1. Get a key: https://hub.aivis-project.com/cloud-api/dashboard
export AIVIS_API_KEY=...

# 2. Smoke test
pip install 'httpx[http2]'
python scripts/smoke_aivis_tts.py

# 3. Config unit test
python extensions/aivis_tts_python/tests/test_config.py
```

### Next

1. Fork `TEN-framework/ten-framework`
2. Copy `extensions/aivis_tts_python` → `ai_agents/agents/ten_packages/extension/aivis_tts_python`
3. Add `voice_assistant_aivis` graph + `AIVIS_API_KEY` to `.env.example`
4. Open PR

Optional demo: wire the same vendor into [recipe-agent-custom-llm-tts](https://github.com/AgoraIO-Conversational-AI/recipe-agent-custom-llm-tts) by replacing the mock tone with Aivis PCM SSE.

## Superseded

**Supertone** was ranked #1 until we found the API sunsets on **2026-08-31** (new signups already closed). Do not contribute it.
