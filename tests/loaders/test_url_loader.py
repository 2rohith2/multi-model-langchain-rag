import logging
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from langchain_core.documents import Document

from loaders.url_loader import load_url_documents


def write_urls(directory: Path, content: str) -> Path:
    url_file = directory / "urls.txt"
    url_file.write_text(content, encoding="utf-8")
    return url_file


@patch("loaders.url_loader.WebBaseLoader")
def test_loads_multiple_utf8_urls_and_preserves_source_metadata(web_loader):
    with TemporaryDirectory() as temp_directory:
        url_file = write_urls(
            Path(temp_directory),
            "https://example.com/one\n\nhttps://example.com/two\n",
        )

        web_loader.side_effect = [
            type(
                "Loader",
                (),
                {
                    "load": lambda self: [
                        Document(
                            page_content="Page one",
                            metadata={"source": "https://example.com/one"},
                        )
                    ]
                },
            )(),
            type(
                "Loader",
                (),
                {
                    "load": lambda self: [
                        Document(
                            page_content="Page two",
                            metadata={"source": "https://example.com/two"},
                        )
                    ]
                },
            )(),
        ]

        documents = load_url_documents(url_file)

    assert [document.page_content for document in documents] == ["Page one", "Page two"]
    assert [document.metadata["source"] for document in documents] == [
        "https://example.com/one",
        "https://example.com/two",
    ]


@patch("loaders.url_loader.WebBaseLoader")
def test_duplicate_urls_are_processed_separately(web_loader):
    with TemporaryDirectory() as temp_directory:
        url_file = write_urls(
            Path(temp_directory),
            "https://example.com/same\nhttps://example.com/same\n",
        )

        web_loader.side_effect = [
            type(
                "Loader",
                (),
                {
                    "load": lambda self: [
                        Document(
                            page_content="First",
                            metadata={"source": "https://example.com/same"},
                        )
                    ]
                },
            )(),
            type(
                "Loader",
                (),
                {
                    "load": lambda self: [
                        Document(
                            page_content="Second",
                            metadata={"source": "https://example.com/same"},
                        )
                    ]
                },
            )(),
        ]

        documents = load_url_documents(url_file)

    assert [document.page_content for document in documents] == ["First", "Second"]
    assert web_loader.call_count == 2


def test_missing_url_file_raises_actionable_error():
    with TemporaryDirectory() as temp_directory:
        missing_file = Path(temp_directory) / "urls.txt"

        try:
            load_url_documents(missing_file)
        except FileNotFoundError as error:
            assert str(missing_file) in str(error)
        else:
            raise AssertionError("Expected missing URL file to raise FileNotFoundError")


@patch("loaders.url_loader.WebBaseLoader")
def test_empty_url_file_returns_no_documents_without_loader_calls(web_loader):
    with TemporaryDirectory() as temp_directory:
        url_file = write_urls(Path(temp_directory), " \n\t\n")

        documents = load_url_documents(url_file)

    assert documents == []
    web_loader.assert_not_called()


def test_invalid_utf8_url_file_is_reported():
    with TemporaryDirectory() as temp_directory:
        url_file = Path(temp_directory) / "urls.txt"
        url_file.write_bytes(b"\xff")

        try:
            load_url_documents(url_file)
        except UnicodeDecodeError:
            pass
        else:
            raise AssertionError(
                "Expected strict UTF-8 decoding to raise UnicodeDecodeError"
            )


@patch("loaders.url_loader.WebBaseLoader")
def test_malformed_and_failed_urls_are_skipped_without_stopping_siblings(
    web_loader, caplog
):
    with TemporaryDirectory() as temp_directory:
        url_file = write_urls(
            Path(temp_directory),
            "not-a-url\nhttps://example.com/fails\nhttps://example.com/works\n",
        )

        failing_loader = type(
            "Loader",
            (),
            {"load": lambda self: (_ for _ in ()).throw(RuntimeError("fetch failed"))},
        )()
        working_loader = type(
            "Loader",
            (),
            {
                "load": lambda self: [
                    Document(
                        page_content="Works",
                        metadata={"source": "https://example.com/works"},
                    )
                ]
            },
        )()
        web_loader.side_effect = [failing_loader, working_loader]

        with caplog.at_level(logging.WARNING, logger="loaders.url_loader"):
            documents = load_url_documents(url_file)

    assert [document.page_content for document in documents] == ["Works"]
    assert "not-a-url" in caplog.text
    assert "https://example.com/fails" in caplog.text
