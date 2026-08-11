#!/usr/bin/env python3
"""Smoke-test Aivis Cloud TTS without the full TEN runtime.

Usage:
  export AIVIS_API_KEY=...
  python scripts/smoke_aivis_tts.py

Optional:
  AIVIS_MODEL_UUID=...  AIVIS_SAMPLE_RATE=16000  AIVIS_TEXT='こんにちは'
"""

from __future__ import annotations

import io
import os
import sys
import wave
from pathlib import Path

import httpx

DEFAULT_BASE_URL = "https://api.aivis-project.com"
DEFAULT_MODEL_UUID = "a59cb814-0083-4369-8542-f51a29e72af7"
DEFAULT_TEXT = "こんにちは。Aivis Cloud API のスモークテストです。"
OUT_PATH = Path("/tmp/aivis_smoke.pcm")


def wav_to_pcm(wav_bytes: bytes) -> tuple[bytes, dict]:
    with wave.open(io.BytesIO(wav_bytes), "rb") as wf:
        info = {
            "channels": wf.getnchannels(),
            "sample_width": wf.getsampwidth(),
            "framerate": wf.getframerate(),
            "frames": wf.getnframes(),
        }
        return wf.readframes(wf.getnframes()), info


def main() -> int:
    api_key = os.environ.get("AIVIS_API_KEY", "").strip()
    if not api_key:
        print(
            "Missing AIVIS_API_KEY.\n"
            "1. Sign up: https://hub.aivis-project.com/cloud-api/dashboard\n"
            "2. Create an API key\n"
            "3. export AIVIS_API_KEY=...\n"
            "4. Re-run this script",
            file=sys.stderr,
        )
        return 1

    model_uuid = os.environ.get("AIVIS_MODEL_UUID", DEFAULT_MODEL_UUID)
    sample_rate = int(os.environ.get("AIVIS_SAMPLE_RATE", "16000"))
    text = os.environ.get("AIVIS_TEXT", DEFAULT_TEXT)
    base_url = os.environ.get("AIVIS_BASE_URL", DEFAULT_BASE_URL).rstrip("/")
    url = f"{base_url}/v1/tts/synthesize"

    body = {
        "model_uuid": model_uuid,
        "text": text,
        "language": "ja",
        "use_ssml": False,
        "output_format": "wav",
        "output_sampling_rate": sample_rate,
        "output_audio_channels": "mono",
        "leading_silence_seconds": 0.0,
        "trailing_silence_seconds": 0.1,
    }

    print(f"POST {url}")
    print(f"model_uuid={model_uuid} sample_rate={sample_rate} chars={len(text)}")

    with httpx.Client(timeout=60.0) as client:
        with client.stream(
            "POST",
            url,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "Accept": "audio/wav",
            },
            json=body,
        ) as resp:
            if resp.status_code >= 400:
                err = resp.read().decode("utf-8", errors="replace")
                print(f"HTTP {resp.status_code}: {err}", file=sys.stderr)
                return 2

            chunks: list[bytes] = []
            for chunk in resp.iter_bytes():
                if chunk:
                    chunks.append(chunk)

    wav_bytes = b"".join(chunks)
    if len(wav_bytes) < 44:
        print(f"Response too small ({len(wav_bytes)} bytes)", file=sys.stderr)
        return 3

    pcm, info = wav_to_pcm(wav_bytes)
    OUT_PATH.write_bytes(pcm)

    duration_s = info["frames"] / max(info["framerate"], 1)
    print(
        f"OK wav={len(wav_bytes)}B pcm={len(pcm)}B "
        f"{info['framerate']}Hz {info['channels']}ch "
        f"{info['sample_width']*8}bit ~{duration_s:.2f}s → {OUT_PATH}"
    )
    print(
        "Play with: "
        f"ffplay -f s16le -ar {info['framerate']} -ac {info['channels']} {OUT_PATH}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
