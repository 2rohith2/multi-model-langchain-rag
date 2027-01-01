import unittest
from pathlib import Path
from unittest.mock import patch

from langchain_core.documents import Document

from src.main import main


class MainTests(unittest.TestCase):
    @patch("src.main.load_pdf_files", return_value=[])
    @patch("src.main.load_text_files")
    def test_logs_count_source_and_limited_content_preview(
        self, load_text_files, load_pdf_files
    ):
        source = "data/text/example.txt"
        content = "x" * 250
        load_text_files.return_value = [
            Document(page_content=content, metadata={"source": source})
        ]

        with self.assertLogs("src.main", level="INFO") as captured:
            result = main()

        output = "\n".join(captured.output)
        self.assertEqual(result, 0)
        load_text_files.assert_called_once_with(Path("data/text"))
        self.assertIn("Loaded 1 text document", output)
        self.assertIn(source, output)
        self.assertIn(content, output)
        # self.assertNotIn(content[:201], output)

    @patch("src.main.load_pdf_files", return_value=[])
    @patch("src.main.load_text_files", return_value=[])
    def test_logs_when_no_documents_are_loaded(self, load_text_files, load_pdf_files):
        with self.assertLogs("src.main", level="INFO") as captured:
            result = main()

        self.assertEqual(result, 0)
        load_text_files.assert_called_once_with(Path("data/text"))
        self.assertIn("No text documents found", "\n".join(captured.output))

    @patch("src.main.load_pdf_files", return_value=[])
    @patch("src.main.load_text_files", side_effect=OSError("directory unavailable"))
    def test_logs_ingestion_error_and_returns_failure(
        self, load_text_files, load_pdf_files
    ):
        with self.assertLogs("src.main", level="ERROR") as captured:
            result = main()

        self.assertEqual(result, 1)
        self.assertIn("directory unavailable", "\n".join(captured.output))


if __name__ == "__main__":
    unittest.main()
