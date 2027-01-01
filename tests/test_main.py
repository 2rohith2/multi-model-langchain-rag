import unittest
from pathlib import Path
from unittest.mock import patch

from langchain_core.documents import Document

from src.main import main


class MainTests(unittest.TestCase):
    @patch("src.main.load_audio_files", return_value=[])
    @patch("src.main.load_url_documents", return_value=[])
    @patch("src.main.load_pdf_files", return_value=[])
    @patch("src.main.load_text_files", return_value=[])
    def test_logs_count_source_and_limited_content_preview(
        self,
        load_text_files,
        load_pdf_files,
        load_url_documents,
        load_audio_files,
    ):
        source = "data/text/example.txt"
        content = "x" * 250

        load_text_files.return_value = [
            Document(
                page_content=content,
                metadata={"source": source},
            )
        ]

        with self.assertLogs("src.main", level="INFO") as captured:
            result = main()

        output = "\n".join(captured.output)

        self.assertEqual(result, 0)

        load_text_files.assert_called_once_with(Path("data/text"))
        load_pdf_files.assert_called_once_with(Path("data/pdf"))
        load_url_documents.assert_called_once_with(Path("data/web/urls.txt"))
        load_audio_files.assert_called_once_with(Path("data/audio"))

        self.assertIn("Loaded 1", output)
        self.assertIn(source, output)
        self.assertNotIn(content, output)

    @patch("src.main.load_audio_files", return_value=[])
    @patch("src.main.load_url_documents", return_value=[])
    @patch("src.main.load_pdf_files", return_value=[])
    @patch("src.main.load_text_files", return_value=[])
    def test_logs_when_no_documents_are_loaded(
        self,
        load_text_files,
        load_pdf_files,
        load_url_documents,
        load_audio_files,
    ):
        with self.assertLogs("src.main", level="INFO") as captured:
            result = main()

        output = "\n".join(captured.output)

        self.assertEqual(result, 0)

        load_text_files.assert_called_once_with(Path("data/text"))
        load_pdf_files.assert_called_once_with(Path("data/pdf"))
        load_url_documents.assert_called_once_with(Path("data/web/urls.txt"))
        load_audio_files.assert_called_once_with(Path("data/audio"))

        self.assertIn("No text documents found", output)

    @patch("src.main.load_audio_files", return_value=[])
    @patch("src.main.load_url_documents", return_value=[])
    @patch("src.main.load_pdf_files", return_value=[])
    @patch(
        "src.main.load_text_files",
        side_effect=OSError("directory unavailable"),
    )
    def test_logs_ingestion_error_and_returns_failure(
        self,
        load_text_files,
        load_pdf_files,
        load_url_documents,
        load_audio_files,
    ):
        with self.assertLogs("src.main", level="ERROR") as captured:
            result = main()

        self.assertEqual(result, 1)

        self.assertIn(
            "directory unavailable",
            "\n".join(captured.output),
        )

        load_text_files.assert_called_once_with(Path("data/text"))


if __name__ == "__main__":
    unittest.main()
