import unittest
from unittest.mock import patch

from main import transcribe_audio_from_bytes


class TestTranscribeAudioFromBytes(unittest.TestCase):
    def test_returns_ffprobe_setup_error_when_missing(self):
        with patch("main.shutil.which", return_value=None):
            result = transcribe_audio_from_bytes(b"not-a-real-audio-file")

        self.assertIn("ffprobe", result)
        self.assertIn("brew install ffmpeg", result)


if __name__ == "__main__":
    unittest.main()
