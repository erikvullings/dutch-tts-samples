#!/usr/bin/env python3
"""Generate canonical samples via Zyphra's public ZONOS3 Hugging Face Spaces.

This is hosted inference, not an Apple Silicon measurement. Uses only this
repository's synthetic Piper references. Requires python3 and curl.
Public Space availability, quotas and server defaults can change.
"""
import argparse
import base64
import io
import json
import os
import subprocess
import tempfile
import wave
from pathlib import Path

from common import ROOT, PROMPTS, REFERENCES, prompts, reference

MODELS = {
    "mini": ("Zyphra/ZONOS3-Mini", "https://zyphra-zonos3-mini.hf.space/v2/generate"),
    "small": ("Zyphra/ZONOS3-Small", "https://zyphra-zonos3-small.hf.space/v1/chat/completions"),
}


def request(model, name, text, seed):
    model_id, url = MODELS[model]
    lang = name[:2]
    ref = reference(f"piper-female-{lang}")
    clip = base64.b64encode(ref.read_bytes()).decode("ascii")
    if model == "mini":
        body = {
            "text": text, "language": "nl" if lang == "nl" else "en_us",
            "speaker_mode": "reference", "speaker_audio_base64": clip,
            "speaker_audio_name": ref.name, "stream": False, "format": "wav", "seed": seed,
        }
    else:
        body = {
            "model": model_id, "messages": [{"role": "user", "content": text}],
            "stage_params": {"preprocessing": {"task": "tts", "references": [
                {"data": clip, "speaker": 1, "text": REFERENCES[lang]}
            ]}},
            "stream": False, "seed": seed,
        }
    # Optional standard Hugging Face authentication; keep tokens out of argv and logs.
    # No automatic retries after quota failures; authenticated use consumes the user's quota.
    token = os.environ.get("HF_TOKEN")
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8") as headers:
        if token:
            if "\n" in token or "\r" in token:
                raise ValueError("Invalid HF_TOKEN")
            headers.write(f"Authorization: Bearer {token}\n")
            headers.flush()
        command = ["curl", "--silent", "--show-error", "--fail-with-body", "--max-time", "240",
                   "-H", "content-type: application/json", "--data-binary", "@-"]
        if token:
            command += ["-H", f"@{headers.name}"]
        result = subprocess.run(command + [url], input=json.dumps(body).encode("utf-8"),
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode:
        raise RuntimeError(f"{model_id} request failed: "
                           f"{result.stderr.decode(errors='replace')} "
                           f"{result.stdout[:1000].decode(errors='replace')}")
    if model == "mini":
        wav = result.stdout
        with wave.open(io.BytesIO(wav), "rb") as f:
            if (f.getnchannels(), f.getsampwidth(), f.getframerate()) != (1, 2, 44100):
                raise ValueError("Unexpected Mini audio format")
            if not f.getnframes() or len(f.readframes(f.getnframes())) != 2 * f.getnframes():
                raise ValueError("Empty or incomplete Mini audio")
        return wav
    result = json.loads(result.stdout)
    if result.get("model") != model_id or result["choices"][0]["finish_reason"] != "stop":
        raise RuntimeError("Unexpected model or incomplete Small generation")
    pcm = base64.b64decode(result["choices"][0]["message"]["audio"]["data"], validate=True)
    if not pcm or len(pcm) % 2:
        raise ValueError("Empty or invalid Small PCM")
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(44100)
        w.writeframes(pcm)
    return buf.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=MODELS, required=True)
    parser.add_argument("--prompts", nargs="+", choices=PROMPTS, default=list(PROMPTS))
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()
    prefix = f"zonos3-{args.model}"
    folder = args.output_dir or ROOT / "samples" / prefix
    folder.mkdir(parents=True, exist_ok=True)
    for name, text in prompts(args.prompts):
        path = folder / f"{prefix}-{name}.wav"
        if path.exists() and not args.overwrite:
            print(f"Skipping existing {path}", flush=True)
            continue
        wav = request(args.model, name, text, args.seed)
        temp = path.with_suffix(".wav.tmp")
        temp.write_bytes(wav)
        temp.replace(path)
        with wave.open(str(path), "rb") as f:
            print(f"Wrote {path} ({f.getnframes() / f.getframerate():.2f}s)", flush=True)


if __name__ == "__main__":
    main()
