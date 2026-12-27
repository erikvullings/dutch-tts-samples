#!/usr/bin/env python3
"""Generate the Dutch benchmark using Kyutai's non-cloning preset voices."""

import argparse
import tempfile
from pathlib import Path

import numpy as np
import torch
import yaml
from pocket_tts import TTSModel
from pocket_tts.utils.config import CONFIGS_DIR

from common import MODELS, OUTPUT, PROMPTS, write_wav

PROMPT_NAMES = ("nl-short", "nl-long", "nl-long-normalized")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompts", nargs="+", choices=PROMPT_NAMES, default=PROMPT_NAMES)
    args = parser.parse_args()

    assets = MODELS / "pocket-presets" / "languages" / "dutch"
    config = yaml.safe_load((CONFIGS_DIR / "dutch.yaml").read_text())
    config["weights_path"] = str(assets / "model.safetensors")
    config["weights_path_without_voice_cloning"] = None
    config["flow_lm"]["lookup_table"]["tokenizer_path"] = str(assets / "tokenizer.json")
    torch.set_num_threads(4)
    with tempfile.TemporaryDirectory() as directory:
        config_path = Path(directory) / "dutch.yaml"
        config_path.write_text(yaml.safe_dump(config))
        model = TTSModel.load_model(config=config_path, temp=0.3, sampler_decode_steps=1,
                                    noise_clamp=None, eos_threshold=-4.0)
    model.has_voice_cloning = False
    for voice in ("daan", "alba"):
        state = model.get_state_for_audio_prompt(assets / "embeddings" / f"{voice}.safetensors")
        for prompt in args.prompts:
            torch.manual_seed(0)
            audio = model.generate_audio(state, PROMPTS[prompt]).detach().cpu().numpy()
            pcm = np.clip(audio * 32767, -32768, 32767).astype("<i2").tobytes()
            output = OUTPUT / f"pocket-preset-{voice}-{prompt}.wav"
            write_wav(output, pcm, model.sample_rate)
            print(f"Wrote {output}", flush=True)


if __name__ == "__main__":
    main()
