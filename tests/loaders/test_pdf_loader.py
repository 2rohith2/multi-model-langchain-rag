import logging
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import pymupdf
from langchain_core.documents import Document

from loaders.pdf_loader import load_pdf_files


class PDFFilesLoaderTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = TemporaryDirectory()

    def tearDown(self):
        self.temp_directory.cleanup()

    def create_pdf(self, path: Path, page_texts: list[str]) -> None:
        document = pymupdf.open()
        for text in page_texts:
            page = document.new_page()
            page.insert_text((72, 72), text)

        document.save(path)
        document.close()

    def test_loads_pages_from_multiple_pdfs_with_source_and_page_metadata(self):
        with TemporaryDirectory() as temp_directory:
            input_directory = Path(temp_directory)
            first_pdf = input_directory / "a.PDF"
            second_pdf = input_directory / "b.pdf"
            self.create_pdf(first_pdf, ["First PDF page zero", "First PDF page one"])
            self.create_pdf(second_pdf, ["Second PDF page zero"])

            documents = load_pdf_files(input_directory)

        assert all(isinstance(document, Document) for document in documents)
        assert [document.metadata["source"] for document in documents] == [
            str(first_pdf),
            str(first_pdf),
            str(second_pdf),
        ]
        assert [document.metadata["page"] for document in documents] == [0, 1, 0]
        assert "First PDF page zero" in documents[0].page_content
        assert "First PDF page one" in documents[1].page_content
        assert "Second PDF page zero" in documents[2].page_content

    def test_skips_non_pdf_files_and_nested_pdf_files(self):
        with TemporaryDirectory() as temp_directory:
            input_directory = Path(temp_directory)
            direct_pdf = input_directory / "direct.pdf"
            self.create_pdf(direct_pdf, ["Direct PDF page"])
            (input_directory / "notes.txt").write_text("not a PDF", encoding="utf-8")
            nested_directory = input_directory / "nested"
            nested_directory.mkdir()
            self.create_pdf(nested_directory / "nested.pdf", ["Nested PDF page"])

            documents = load_pdf_files(input_directory)

        assert len(documents) == 1
        assert "Direct PDF page" in documents[0].page_content
        assert documents[0].metadata["source"] == str(direct_pdf)

    def test_missing_directory_raises_actionable_error(self):
        with TemporaryDirectory() as temp_directory:
            missing_directory = Path(temp_directory) / "missing"

            try:
                load_pdf_files(missing_directory)
            except FileNotFoundError as error:
                assert str(missing_directory) in str(error)
            else:
                raise AssertionError(
                    "Expected missing directory to raise FileNotFoundError"
                )

    def test_non_directory_path_raises_not_a_directory_error(self):
        with TemporaryDirectory() as temp_directory:
            file_path = Path(temp_directory) / "not-a-directory.pdf"
            file_path.write_bytes(b"not a directory")

            try:
                load_pdf_files(file_path)
            except NotADirectoryError:
                pass
            else:
                raise AssertionError("Expected file path to raise NotADirectoryError")

    def test_empty_directory_returns_no_documents(self):
        with TemporaryDirectory() as temp_directory:
            assert load_pdf_files(Path(temp_directory)) == []

    def test_skips_empty_and_corrupt_pdfs_and_continues_with_valid_siblings(self):
        with TemporaryDirectory() as temp_directory:
            input_directory = Path(temp_directory)
            empty_pdf = input_directory / "empty.pdf"
            corrupt_pdf = input_directory / "corrupt.pdf"
            valid_pdf = input_directory / "valid.pdf"

            empty_pdf.write_bytes(b"")
            corrupt_pdf.write_bytes(b"not a valid PDF")

            self.create_pdf(valid_pdf, ["Valid sibling page"])

            with self.assertLogs(
                logger="loaders.pdf_loader", level=logging.WARNING
            ) as log_context:
                documents = load_pdf_files(input_directory)

        log_output = "\n".join(log_context.output)

        assert len(documents) == 1
        assert "Valid sibling page" in documents[0].page_content
        assert documents[0].metadata["source"] == str(valid_pdf)
        assert str(empty_pdf) in log_output
        assert str(corrupt_pdf) in log_output


if __name__ == "__main__":
    unittest.main()
