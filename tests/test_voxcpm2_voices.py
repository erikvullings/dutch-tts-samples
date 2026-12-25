import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))


@unittest.skipUnless(
    all(importlib.util.find_spec(name) for name in ("mlx", "mlx_audio", "numpy")),
    "VoxCPM2 MLX dependencies are not installed",
)
class VoxCPM2VoicesTest(unittest.TestCase):
    def test_selected_voice_uses_its_long_sample_as_reference(self):
        import numpy as np
        import voxcpm2_voices

        calls = []

        def generate(**kwargs):
            calls.append(kwargs)
            return [SimpleNamespace(audio=np.zeros(16, dtype=np.float32), sample_rate=48000)]

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            model_path = root / "models" / "voxcpm2"
            model_path.mkdir(parents=True)
            (model_path / "config.json").touch()
            model = SimpleNamespace(generate=generate)
            write = Mock()
            with patch.object(voxcpm2_voices, "ROOT", root), \
                    patch.object(voxcpm2_voices, "load_model", return_value=model), \
                    patch.object(voxcpm2_voices, "audio_write", write), \
                    patch.object(sys, "argv", ["voxcpm2_voices.py", "--voice", "male-deep"]):
                voxcpm2_voices.main()

            reference = root / "samples" / "voxcpm2" / "voxcpm2-male-deep-nl-long.wav"
            self.assertEqual(len(calls), 3)
            self.assertEqual(calls[0]["instruct"], voxcpm2_voices.VOICES["male-deep"][0])
            self.assertNotIn("ref_audio", calls[0])
            self.assertTrue(all(call["ref_audio"] == str(reference) for call in calls[1:]))
            self.assertEqual([call["text"] for call in calls],
                             [voxcpm2_voices.PROMPTS[name] for name in voxcpm2_voices.PROMPT_ORDER])
            self.assertEqual(write.call_count, 3)


if __name__ == "__main__":
    unittest.main()
