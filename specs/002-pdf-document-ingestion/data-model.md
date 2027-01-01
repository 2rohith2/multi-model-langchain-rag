# Data Model: PDF Document Ingestion

## PDF Source

Represents one direct-child PDF candidate in the configured input directory.

- `path`: Filesystem path to the PDF candidate; its suffix matches `.pdf` case-insensitively.
- `load outcome`: Loaded, skipped because opening/parsing failed, or not selected because the path is not a PDF file.
- `page count`: Number of pages reported by the PDF loader for a successfully loaded source.

Validation and behavior:

- The source is a regular file directly within `data/pdf/`; discovery is not recursive.
- A PDF that fails to open or parse is skipped as one source and reported with its path.
- A failing PDF does not prevent valid sibling PDFs from loading.

## PDF Page Document

Represents one extracted page returned as a LangChain Core `Document`.

- `page_content`: Text extracted from one readable PDF page.
- `metadata.source`: Source path identifying the originating PDF, preserved from `PyMuPDFLoader`.
- `metadata.page`: Original zero-based page index supplied by `PyMuPDFLoader`; this value is preserved without renumbering.

Relationship: one successfully loaded `PDF Source` produces zero or more `PDF Page Document` instances, one per readable page. A directory scan combines page documents from all successfully loaded PDF sources in deterministic file order and loader page order.

## Ingestion Lifecycle

`directory validation -> direct-child PDF discovery -> deterministic ordering -> per-file page loading -> combined page-document collection`

A missing directory terminates the operation with `FileNotFoundError`. A present directory with no PDF candidates returns an empty collection. A candidate that fails during loading is logged and skipped; processing continues with the next candidate.
