import logging
from pathlib import Path
from urllib.parse import urlparse

from langchain_community.document_loaders import WebBaseLoader
from langchain_core.documents import Document

logger = logging.getLogger(__name__)


def _is_http_url(value: str) -> bool:
    parsed = urlparse(value)
    return parsed.scheme.lower() in {"http", "https"} and bool(parsed.netloc)


def load_url_documents(url_file: Path = Path("data/web/urls.txt")) -> list[Document]:
    """Load the URL list and fetch each valid web address independently."""
    url_file = Path(url_file)

    if not url_file.exists():
        raise FileNotFoundError(f"URL list does not exist: {url_file}")

    if not url_file.is_file():
        raise NotADirectoryError(f"URL list path is not a file: {url_file}")

    text = url_file.read_text(encoding="utf-8")

    entries = [line.strip() for line in text.splitlines() if line.strip()]
    if not entries:
        return []

    documents = []
    for url in entries:
        if not _is_http_url(url):
            logger.warning("Skipping malformed URL %s", url)
            continue

        try:
            loaded_documents = WebBaseLoader(
                web_paths=[url],
                bs_get_text_kwargs={"separator": " ", "strip": True},
                continue_on_failure=False,
                raise_for_status=True,
                show_progress=False,
            ).load()
        except Exception as error:
            logger.warning("Skipping URL %s: %s", url, str(error))
            continue

        documents.extend(loaded_documents)

    return documents
