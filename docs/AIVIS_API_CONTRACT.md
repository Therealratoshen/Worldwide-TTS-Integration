# Aivis Cloud API — contract notes

Target for TEN PR: `aivis_tts_python` (Japan specialty TTS).

## Why Aivis (not Supertone)

| | Supertone | Aivis Cloud |
|---|---|---|
| Regional win | Korea | **Japan** |
| New signups | Ended 2026-07-23 | Open (freemium) |
| Service life | Shuts down **2026-08-31** | Active (Cloud API GA Feb 2026) |
| Agent fit | HTTP stream | HTTP stream WAV/MP3/Opus |

## Endpoint

```
POST {base_url}/v1/tts/synthesize
Authorization: Bearer {api_key}
Content-Type: application/json
```

Default `base_url`: `https://api.aivis-project.com`

## Minimal body (TEN)

```json
{
  "model_uuid": "a59cb814-0083-4369-8542-f51a29e72af7",
  "text": "こんにちは",
  "language": "ja",
  "use_ssml": false,
  "output_format": "wav",
  "output_sampling_rate": 16000,
  "output_audio_channels": "mono",
  "leading_silence_seconds": 0.0,
  "trailing_silence_seconds": 0.1
}
```

Response: binary `audio/wav` stream (header in first chunk). Extension strips WAV → PCM16.

## Auth errors

- `401` / `403` → `INVALID_KEY_ERROR`
- other `4xx`/`5xx` → `ERROR`

## Signup

1. https://hub.aivis-project.com/cloud-api/dashboard
2. Create API key → `AIVIS_API_KEY`
3. Model UUID from AivisHub (public demo UUID is fine for smoke)

## Docs

- OpenAPI / Swagger: https://api.aivis-project.com/v1/docs
- Realtime demo: https://api.aivis-project.com/v1/demo/realtime-streaming
- TEN TTS guide: https://docs.agora.io/en/ai/reference/ten-agent/create-tts-extension
