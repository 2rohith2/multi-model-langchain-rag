import logging
from pathlib import Path

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_core.documents import Document

logger = logging.getLogger(__name__)


def load_pdf_files(directory: Path = Path("data/pdf")) -> list[Document]:
    """Load direct-child PDF files as page-level LangChain documents."""
    directory = Path(directory)
    if not directory.exists():
        raise FileNotFoundError(f"PDF input directory does not exist: {directory}")
    if not directory.is_dir():
        raise NotADirectoryError(f"PDF input path is not a directory: {directory}")

    documents = []
    for source_path in sorted(directory.iterdir()):
        if not source_path.is_file() or source_path.suffix.lower() != ".pdf":
            continue

        try:
            loaded_documents = PyMuPDFLoader(
                file_path=str(source_path),
                mode="page",
            ).load()
        except (OSError, RuntimeError) as error:
            reason = error.__cause__ or error
            logger.warning("Skipping PDF file %s: %s", source_path, str(reason))
            continue

        documents.extend(loaded_documents)

    return documents
