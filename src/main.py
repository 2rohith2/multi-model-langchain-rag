import logging
from pathlib import Path

from loaders.audio_loader import load_audio_files
from loaders.pdf_loader import load_pdf_files
from loaders.text_loader import load_text_files
from loaders.url_loader import load_url_documents

logger = logging.getLogger(__name__)
TEXT_DIRECTORY = Path("data/text")
PDF_DIRECTORY = Path("data/pdf")
WEB_DIRECTORY = Path("data/web/urls.txt")
AUDIO_DIRECTORY = Path("data/audio")


def main() -> int:
    """Load text documents and log a concise summary for each source."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    try:
        documents = load_text_files(TEXT_DIRECTORY)
        documents.extend(load_pdf_files(PDF_DIRECTORY))
        documents.extend(load_url_documents(WEB_DIRECTORY))
        documents.extend(load_audio_files(AUDIO_DIRECTORY))
    except Exception:
        logger.exception("Text ingestion failed for %s", TEXT_DIRECTORY)
        return 1

    logger.info(f"Loaded {len(documents)} text document(s).")
    if not documents:
        logger.info("No text documents found in %s.", TEXT_DIRECTORY)
        return 0

    for document in documents:
        source = document.metadata.get("source", "<unknown>")
        logger.info("Source: %s", source)
        logger.info("Content: %s", document.page_content[:200])

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
