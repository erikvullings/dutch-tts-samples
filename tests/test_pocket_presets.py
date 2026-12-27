import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, call, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))


@unittest.skipUnless(
    all(importlib.util.find_spec(name) for name in ("numpy", "torch", "yaml", "pocket_tts")),
    "Pocket TTS dependencies are not installed",
)
class PocketPresetsTest(unittest.TestCase):
    def test_uses_local_non_cloning_checkpoint_and_preset_embeddings(self):
        import torch
        import yaml
        import pocket_presets

        model = SimpleNamespace(
            has_voice_cloning=True,
            sample_rate=24000,
            generate_audio=Mock(return_value=torch.zeros(8)),
        )

        def preset(path):
            self.assertFalse(model.has_voice_cloning)
            return f"{path.stem}-state"

        model.get_state_for_audio_prompt = Mock(side_effect=preset)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            assets = root / "models" / "pocket-presets" / "languages" / "dutch"

            def load_model(*, config, **kwargs):
                settings = yaml.safe_load(config.read_text())
                self.assertEqual(settings["weights_path"], str(assets / "model.safetensors"))
                self.assertIsNone(settings["weights_path_without_voice_cloning"])
                self.assertEqual(settings["flow_lm"]["lookup_table"]["tokenizer_path"],
                                 str(assets / "tokenizer.json"))
                return model

            with patch.object(pocket_presets, "MODELS", root / "models"), \
                    patch.object(pocket_presets, "OUTPUT", root / "output"), \
                    patch.object(pocket_presets.TTSModel, "load_model", side_effect=load_model), \
                    patch.object(pocket_presets, "write_wav") as write, \
                    patch.object(sys, "argv", ["pocket_presets.py", "--prompts",
                                               "nl-long", "nl-long-normalized"]):
                pocket_presets.main()

            self.assertFalse(model.has_voice_cloning)
            self.assertEqual(model.get_state_for_audio_prompt.call_args_list, [
                call(assets / "embeddings" / "daan.safetensors"),
                call(assets / "embeddings" / "alba.safetensors"),
            ])
            self.assertEqual(model.generate_audio.call_args_list, [
                call("daan-state", pocket_presets.PROMPTS["nl-long"]),
                call("daan-state", pocket_presets.PROMPTS["nl-long-normalized"]),
                call("alba-state", pocket_presets.PROMPTS["nl-long"]),
                call("alba-state", pocket_presets.PROMPTS["nl-long-normalized"]),
            ])
            self.assertEqual([entry.args[0].name for entry in write.call_args_list], [
                f"pocket-preset-{voice}-{prompt}.wav"
                for voice in ("daan", "alba") for prompt in ("nl-long", "nl-long-normalized")
            ])


if __name__ == "__main__":
    unittest.main()
