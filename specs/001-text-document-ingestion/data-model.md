# Data Model: Text Document Ingestion

## Text Source

Represents one direct child of the configured input directory.

- `path`: Filesystem path passed to the loader; the suffix must be `.txt`, case-insensitively.
- `content`: UTF-8 text read from the source.
- `read outcome`: Loaded, skipped as empty/whitespace-only, or skipped after a read/decode failure.

Validation and behavior:

- The source must be a regular file directly within the configured directory.
- Decoding is strict UTF-8; bytes that are not valid UTF-8 do not produce a document.
- A failed source does not prevent other valid files in the same directory from loading.

## Loaded Text Document

Represents usable text exposed to downstream RAG processing as a LangChain Core `Document`.

- `page_content`: Non-empty, non-whitespace UTF-8 text from one source.
- `metadata.source`: String path identifying the originating source, provided by LangChain Community `TextLoader`.

Relationship: one `Text Source` produces zero or one `Loaded Text Document`. Empty, whitespace-only, and unreadable sources produce no document and are reported through a source-specific warning.

## Ingestion Lifecycle

`directory validation -> direct-child discovery -> deterministic ordering -> per-file UTF-8 read -> empty-content filter -> Document collection`

A missing directory terminates the operation with `FileNotFoundError`. Per-file read or decoding failures are logged and skipped; directory enumeration failures are not silently suppressed.
