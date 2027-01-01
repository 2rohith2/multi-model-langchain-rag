import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from langchain_core.documents import Document

from loaders.text_loader import load_text_files


class TextFilesLoaderTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = TemporaryDirectory()
        self.input_directory = Path(self.temp_directory.name)

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_loads_utf8_content_and_source_metadata(self):
        source_path = self.input_directory / "greeting.txt"
        source_path.write_text("Hello, world!", encoding="utf-8")

        documents = load_text_files(self.input_directory)

        self.assertEqual(len(documents), 1)
        self.assertIsInstance(documents[0], Document)
        self.assertEqual(documents[0].page_content, "Hello, world!")
        self.assertEqual(documents[0].metadata["source"], str(source_path))

    def test_preserves_non_ascii_utf8_characters(self):
        source_path = self.input_directory / "unicode.txt"
        content = "Caf\u00e9, \u6771\u4eac"
        source_path.write_text(content, encoding="utf-8")

        documents = load_text_files(self.input_directory)

        self.assertEqual(documents[0].page_content, content)

    def test_discovers_sorted_direct_child_txt_files_case_insensitively(self):
        first_path = self.input_directory / "A.TXT"
        second_path = self.input_directory / "b.txt"
        first_path.write_text("first", encoding="utf-8")
        second_path.write_text("second", encoding="utf-8")
        (self.input_directory / "ignore.md").write_text("ignore", encoding="utf-8")
        nested_directory = self.input_directory / "nested"
        nested_directory.mkdir()
        (nested_directory / "nested.txt").write_text("nested", encoding="utf-8")

        documents = load_text_files(self.input_directory)

        self.assertEqual(
            [document.page_content for document in documents],
            ["first", "second"],
        )
        self.assertEqual(
            [document.metadata["source"] for document in documents],
            [str(first_path), str(second_path)],
        )

    def test_missing_directory_raises_actionable_error(self):
        missing_directory = self.input_directory / "missing"

        with self.assertRaises(FileNotFoundError) as error:
            load_text_files(missing_directory)

        self.assertIn(str(missing_directory), str(error.exception))

    def test_non_directory_path_raises_not_a_directory_error(self):
        source_path = self.input_directory / "source.txt"
        source_path.write_text("text", encoding="utf-8")

        with self.assertRaises(NotADirectoryError):
            load_text_files(source_path)

    def test_skips_empty_and_whitespace_files_with_source_warnings(self):
        empty_path = self.input_directory / "empty.txt"
        whitespace_path = self.input_directory / "whitespace.txt"
        valid_path = self.input_directory / "valid.txt"
        empty_path.write_text("", encoding="utf-8")
        whitespace_path.write_text(" \n\t", encoding="utf-8")
        valid_path.write_text("usable text", encoding="utf-8")

        with self.assertLogs("loaders.text_loader", level="WARNING") as captured:
            documents = load_text_files(self.input_directory)

        self.assertEqual(
            [document.page_content for document in documents], ["usable text"]
        )
        warning_output = "\n".join(captured.output)
        self.assertIn(str(empty_path), warning_output)
        self.assertIn(str(whitespace_path), warning_output)

    def test_invalid_utf8_is_reported_and_valid_siblings_are_loaded(self):
        invalid_path = self.input_directory / "invalid.txt"
        valid_path = self.input_directory / "valid.txt"
        invalid_path.write_bytes(bytes([0xFF]))
        valid_path.write_text("usable text", encoding="utf-8")

        with self.assertLogs("loaders.text_loader", level="WARNING") as captured:
            documents = load_text_files(self.input_directory)

        self.assertEqual(
            [document.page_content for document in documents], ["usable text"]
        )
        warning_output = "\n".join(captured.output)
        self.assertIn(str(invalid_path), warning_output)
        self.assertIn("utf-8", warning_output)


if __name__ == "__main__":
    unittest.main()
