import logging
from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_core.documents import Document

logger = logging.getLogger(__name__)


def load_text_files(directory: Path = Path("data/text")) -> list[Document]:
    """Load direct-child UTF-8 text files as LangChain documents."""
    directory = Path(directory)
    if not directory.exists():
        raise FileNotFoundError(f"Text input directory does not exist: {directory}")
    if not directory.is_dir():
        raise NotADirectoryError(f"Text input path is not a directory: {directory}")

    documents = []

    for aFile in sorted(directory.iterdir()):
        if not aFile.is_file() or aFile.suffix.lower() != ".txt":
            continue

        try:
            loaded_documents = TextLoader(
                file_path=aFile,
                encoding="utf-8",
                autodetect_encoding=False,
            ).load()
        except (OSError, RuntimeError) as error:
            reason = error.__cause__ or error
            logger.warning("Skipping text file %s: %s", aFile, reason)
            continue

        for document in loaded_documents:
            if not document.page_content.strip():
                logger.warning("Skipping empty text file %s", aFile)
                continue
            documents.append(document)

    return documents
