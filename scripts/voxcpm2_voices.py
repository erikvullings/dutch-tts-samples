#!/usr/bin/env python3
"""Generate additional Dutch VoxCPM2 voice designs."""

import argparse

import mlx.core as mx
import numpy as np
from mlx_audio.audio_io import write as audio_write
from mlx_audio.tts.utils import load_model

from common import PROMPTS, ROOT

VOICES = {
    "female-warm": ("A warm adult female voice speaking Dutch naturally and calmly.", 242),
    "female-bright": ("A bright adult female voice speaking Dutch clearly and conversationally.", 45),
    "male-warm": ("A warm adult male voice speaking Dutch naturally and calmly.", 148),
    "male-deep": ("A deep adult male voice speaking Dutch clearly and steadily.", 51),
    "male-clear": ("A clear adult male voice speaking Dutch in a friendly conversational tone.", 54),
}
PROMPT_ORDER = ("nl-long", "nl-short", "nl-long-normalized")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--voice", choices=VOICES, action="append")
    args = parser.parse_args()

    model_path = ROOT / "models" / "voxcpm2"
    if not (model_path / "config.json").is_file():
        raise FileNotFoundError("Download the pinned VoxCPM2 checkpoint into models/voxcpm2")
    model = load_model(str(model_path))
    for voice, (description, seed) in VOICES.items():
        if args.voice and voice not in args.voice:
            continue
        reference = None
        for prompt_index, name in enumerate(PROMPT_ORDER):
            mx.random.seed(seed + prompt_index)
            kwargs = {"inference_timesteps": 7, "cfg_value": 2.0}
            if reference is None:
                kwargs["instruct"] = description
            else:
                kwargs["ref_audio"] = str(reference)
            chunks = []
            sample_rate = None
            for result in model.generate(text=PROMPTS[name], **kwargs):
                chunks.append(np.asarray(result.audio, dtype=np.float32).reshape(-1))
                sample_rate = result.sample_rate
            if not chunks or not sample_rate:
                raise RuntimeError(f"VoxCPM2 generated no audio for {voice}, {name}")
            output = ROOT / "samples" / "voxcpm2" / f"voxcpm2-{voice}-{name}.wav"
            audio_write(str(output), np.concatenate(chunks), sample_rate)
            print(f"Wrote {output}", flush=True)
            if reference is None:
                reference = output


if __name__ == "__main__":
    main()
