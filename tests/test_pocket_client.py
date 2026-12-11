import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import pocket_client


class Response:
    def __init__(self):
        self.chunks = iter([b"\x00\x00", b""])

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def read(self):
        return b""

    def read1(self, size):
        return next(self.chunks)


class PocketClientTest(unittest.TestCase):
    def run_client(self, arguments):
        calls = []

        def post(url, body):
            calls.append((url, body))
            return Response()

        with patch.object(sys, "argv", ["pocket_client.py", "--lang", "nl", *arguments]), \
                patch.object(pocket_client, "post", side_effect=post), \
                patch.object(pocket_client, "prompts", return_value=[("nl-short", "test")]), \
                patch.object(pocket_client, "write_wav"), \
                patch.object(pocket_client, "save_results"):
            pocket_client.main()
        return calls

    def test_registers_reference_once_for_multiple_speech_calls(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "reference.wav"
            path.write_bytes(b"reference")
            calls = self.run_client(["--reference-wav", str(path), "--voice-name", "example"])
        self.assertEqual([url.rsplit("/", 1)[-1] for url, _ in calls], ["voices", "speech", "speech"])
        self.assertEqual(calls[0][1], {"name": "example", "wav_b64": "cmVmZXJlbmNl"})
        self.assertTrue(all(body["voice"] == "example" for _, body in calls[1:]))

    def test_reuses_registered_voice_without_reading_or_uploading_reference(self):
        calls = self.run_client(["--reuse-voice", "--voice-name", "example"])
        self.assertEqual(len(calls), 2)
        self.assertTrue(all(url.endswith("/speech") and body["voice"] == "example" for url, body in calls))

    def test_registers_exported_state_without_uploading_wav(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "voice.safetensors"
            path.write_bytes(b"state")
            calls = self.run_client(["--voice-state", str(path), "--voice-name", "example"])
        self.assertEqual(calls[0][1], {"name": "example", "state_b64": "c3RhdGU="})


if __name__ == "__main__":
    unittest.main()
