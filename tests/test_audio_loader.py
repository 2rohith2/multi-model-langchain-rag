import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from langchain_core.documents import Document

from loaders.audio_config import AudioConfig
from loaders.audio_loader import load_audio_file, load_audio_files


class AudioLoaderTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = TemporaryDirectory()
        self.directory = Path(self.temp_directory.name)

    def tearDown(self):
        self.temp_directory.cleanup()

    def write_audio(self, name: str, content: bytes = b"RIFFdemo") -> Path:
        path = self.directory / name
        path.write_bytes(content)
        return path

    @patch("loaders.audio_loader._create_whisper_model")
    def test_successful_transcription_and_document_metadata(self, create_model):
        audio_path = self.write_audio("meeting.wav")
        model = create_model.return_value
        model.transcribe.return_value = (
            iter(
                [
                    type("Segment", (), {"text": " Hello ", "language": "en"})(),
                    type("Segment", (), {"text": "world", "language": "en"})(),
                ]
            ),
            type("Info", (), {"language": "en"})(),
        )
        config = AudioConfig(
            model_name="small", device="cpu", compute_type="int8", language=None
        )

        document = load_audio_file(audio_path, config)

        self.assertIsInstance(document, Document)
        self.assertEqual(document.page_content, "Hello world")
        self.assertEqual(document.metadata["source"], str(audio_path))
        self.assertEqual(document.metadata["filename"], "meeting.wav")
        self.assertEqual(document.metadata["file_type"], "wav")
        self.assertEqual(document.metadata["file_size"], audio_path.stat().st_size)
        self.assertEqual(document.metadata["transcription_model"], "small")
        self.assertEqual(document.metadata["language"], "en")
        self.assertEqual(document.metadata["source_type"], "audio")

    @patch("loaders.audio_loader._create_whisper_model")
    def test_explicit_language_is_used_and_recorded(self, create_model):
        audio_path = self.write_audio("speech.mp3")
        model = create_model.return_value
        model.transcribe.return_value = (
            iter([type("Segment", (), {"text": "Bonjour", "language": "fr"})()]),
            type("Info", (), {"language": "fr"})(),
        )
        config = AudioConfig(language="fr")

        document = load_audio_file(audio_path, config)

        model.transcribe.assert_called_once()
        self.assertEqual(model.transcribe.call_args.kwargs["language"], "fr")
        self.assertEqual(document.metadata["language"], "fr")

    def test_missing_audio_file_raises_file_not_found(self):
        missing_path = self.directory / "missing.wav"

        with self.assertRaises(FileNotFoundError):
            load_audio_file(missing_path)

    def test_empty_audio_file_raises_value_error(self):
        audio_path = self.write_audio("empty.wav", b"")

        with self.assertRaises(ValueError):
            load_audio_file(audio_path)

    def test_unsupported_format_raises_value_error(self):
        audio_path = self.write_audio("notes.txt", b"not audio")

        with self.assertRaises(ValueError):
            load_audio_file(audio_path)

    @patch("loaders.audio_loader._create_whisper_model")
    def test_transcription_failure_raises_error(self, create_model):
        audio_path = self.write_audio("broken.wav")
        create_model.return_value.transcribe.side_effect = RuntimeError("decode failed")

        with self.assertRaises(RuntimeError):
            load_audio_file(audio_path)

    @patch("loaders.audio_loader._create_whisper_model")
    def test_mixed_batch_keeps_valid_documents_and_skips_failures(self, create_model):
        valid_path = self.write_audio("a.wav")
        empty_path = self.write_audio("b.mp3", b"")
        unsupported_path = self.write_audio("c.txt", b"skip")
        broken_path = self.write_audio("d.flac")

        model = create_model.return_value

        def transcribe(path, **kwargs):
            if str(path) == str(broken_path):
                raise RuntimeError("corrupt audio")
            return (
                iter(
                    [type("Segment", (), {"text": "Valid result", "language": "en"})()]
                ),
                type("Info", (), {"language": "en"})(),
            )

        model.transcribe.side_effect = transcribe

        documents = load_audio_files(self.directory)

        self.assertEqual(len(documents), 1)
        self.assertEqual(documents[0].page_content, "Valid result")
        self.assertEqual(documents[0].metadata["source"], str(valid_path))

    def test_configuration_defaults_and_gpu_settings(self):
        default_config = AudioConfig()
        gpu_config = AudioConfig(device="cuda", compute_type="float16", language="de")

        self.assertEqual(default_config.model_name, "small")
        self.assertEqual(default_config.device, "cpu")
        self.assertEqual(default_config.compute_type, "int8")
        self.assertIsNone(default_config.language)
        self.assertEqual(gpu_config.device, "cuda")
        self.assertEqual(gpu_config.compute_type, "float16")
        self.assertEqual(gpu_config.language, "de")


if __name__ == "__main__":
    unittest.main()
