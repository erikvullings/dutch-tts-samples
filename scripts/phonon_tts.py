#!/usr/bin/env python3
"""Generate Dutch Phonon samples using the local Q8 checkpoint."""

import argparse

import numpy as np
import ptts

from common import MODELS, OUTPUT, WARMUP, Measure, prompts, save_results, write_wav

VOICES = {
    "ingrid": "TMGTBijOEMQhDd6x",
    "eva": "xHb5UQPRvbzBPuhX",
    "annemiek": "lrAO0rYsFwoBIdpH",
    "thijs": "VsPYagmioRP34WvJ",
    "rutger": "7PHhi7FbtTtc6KqE",
    "maarten": "bdMubAaVnuVJ9YoF",
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompts", nargs="*")
    parser.add_argument("--voice", choices=["default", *VOICES], default="default")
    args = parser.parse_args()

    ptts.set_num_threads(4)
    model = ptts.TTS(str(MODELS / "phonon"), lang="nl", device="cpu", quant="q8",
                     temperature=0.3, seed=42)
    if args.voice != "default":
        model.add_voice(args.voice, MODELS / "phonon" / "voices" / f"{VOICES[args.voice]}.safetensors")
    prefix = "phonon" if args.voice == "default" else f"phonon-{args.voice}"
    jobs = [("nl-warmup", WARMUP["nl"])]
    jobs += [(name, text) for name, text in prompts(args.prompts) if name.startswith("nl-")]
    rows = []
    for name, text in jobs:
        chunks = []
        with Measure() as measure:
            with model.stream(text, voice=args.voice, seed=42) as stream:
                for chunk in stream:
                    measure.chunk()
                    chunks.append(chunk)
        if not chunks:
            raise RuntimeError(f"No audio generated for {name}")
        audio = np.concatenate(chunks)
        if not audio.size or not np.isfinite(audio).all():
            raise RuntimeError(f"Invalid audio generated for {name}")
        pcm = (np.clip(audio, -1.0, 1.0) * 32767).astype("<i2").tobytes()
        path = None if name == "nl-warmup" else OUTPUT / f"{prefix}-{name}.wav"
        if path:
            write_wav(path, pcm, model.sample_rate)
        rows.append(measure.row(len(audio) / model.sample_rate, engine="ptts",
                                prompt=name, voice=args.voice, file=str(path) if path else None))
        print(rows[-1], flush=True)
    save_results(f"{prefix}-nl", rows)


if __name__ == "__main__":
    main()
