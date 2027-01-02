#!/usr/bin/env python3
"""Generate comparable Dutch and English samples with the Orin TTS presets."""

import argparse
import importlib.metadata
import sys

import numpy as np
import soundfile as sf

from common import MODELS, ROOT, WARMUP, prompts

MODEL_ID = "iForge-Technologies/Orin-TTS"
REVISION = "e8c4a0e396212d2c1cee934d1ecb5deab8c47235"
MODEL_DIR = MODELS / "orin-tts"
OUTPUT = ROOT / "samples" / "orin"
VOICES = ("aria", "maya", "elena", "zara", "nina",
          "alex", "ryan", "kieran", "dev", "marcus")
PARAMETERS = {"steps": 8, "speed": 1.0, "seed": 42}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--voice", choices=VOICES, action="append",
                        help="Preset to generate; defaults to all ten")
    parser.add_argument("--prompts", nargs="+", help="Prompt names or language prefixes")
    args = parser.parse_args()

    sys.path.insert(0, str(MODEL_DIR))
    from orin_tts.infer import OrinTTS

    selected = prompts(args.prompts)
    if not selected:
        raise ValueError("No matching prompts")
    model = OrinTTS(MODEL_DIR, providers=["CPUExecutionProvider"])
    OUTPUT.mkdir(parents=True, exist_ok=True)
    print(f"Model: {MODEL_ID} at {REVISION}; CPUExecutionProvider; "
          f"onnxruntime {importlib.metadata.version('onnxruntime')}; {PARAMETERS}",
          flush=True)

    for voice in args.voice or VOICES:
        for language in sorted({name[:2] for name, _ in selected}):
            model.synthesize(WARMUP[language], voice=f"orin_{voice}", lang=language,
                             **PARAMETERS)
        for name, text in selected:
            wav, _ = model.synthesize(text, voice=f"orin_{voice}", lang=name[:2],
                                      **PARAMETERS)
            wav = np.asarray(wav, dtype=np.float32).reshape(-1)
            if not wav.size or not np.isfinite(wav).all():
                raise ValueError(f"Invalid audio for orin_{voice}, {name}")
            path = OUTPUT / f"orin-{voice}-{name}.wav"
            sf.write(path, wav, model.sample_rate, subtype="FLOAT")
            print(f"Wrote {path} ({len(wav) / model.sample_rate:.2f} s, "
                  f"peak {np.max(np.abs(wav)):.3f})", flush=True)


if __name__ == "__main__":
    main()
