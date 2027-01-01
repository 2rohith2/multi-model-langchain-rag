# PDF Loader Contract

## Entry Point

`load_pdf_files(directory: Path = Path("data/pdf")) -> list[Document]`

The callable belongs in `src/loaders/pdf_loader.py` and is imported as `loaders.pdf_loader.load_pdf_files` for use by application orchestration.

## Input

- `directory` identifies the folder to scan. The default is `data/pdf/` relative to the process working directory.
- The directory must exist and be readable.
- Only regular direct-child files with a `.pdf` suffix are candidates; extension matching is case-insensitive.

## Successful Result

- Return one LangChain Core `Document` per readable page, grouped by sorted PDF filename and then in page order.
- Preserve the page text in `page_content`.
- Preserve `metadata["source"]` and `metadata["page"]` from `PyMuPDFLoader`. The page value is the original zero-based page index and is not converted to one-based numbering.
- Return an empty list if the directory exists but contains no eligible PDF files.

## Failure Behavior

- A missing directory raises `FileNotFoundError` naming the requested directory. A path that exists but is not a directory raises `NotADirectoryError`.
- A PDF that cannot be opened or parsed is logged with its source path and skipped as a unit. Valid sibling PDFs continue to load.
- Directory enumeration failures propagate to the caller; they are not converted into a successful empty result.
- Non-PDF files and nested folders are ignored.

## Side Effects

The loader reads local PDF files and emits source-specific warnings for skipped invalid files. It does not modify sources, change existing text ingestion, call remote services, or perform splitting, embedding, vector storage, or RAG orchestration.
