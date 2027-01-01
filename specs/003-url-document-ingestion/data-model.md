# Data Model: URL Document Ingestion

## URL List

Represents the only configured URL source file.

- `path`: Fixed project-root path `data/web/urls.txt`.
- `encoding`: Strict UTF-8.
- `entries`: Ordered nonblank lines, one HTTP(S) address per line.
- `load outcome`: Loaded, absent, empty, or contains malformed entries.

Validation and behavior:

- The file must exist and be readable.
- Blank lines are excluded; surrounding whitespace is removed.
- A line is usable only when it is an absolute HTTP or HTTPS URL with a host.
- Malformed entries are logged and excluded without preventing later entries.
- Duplicate addresses remain separate entries and retain list order.

## Web Page Document

Represents content loaded from one usable address.

- `page_content`: Extracted web page text returned by `WebBaseLoader`.
- `metadata.source`: Originating URL supplied to `WebBaseLoader`.
- `metadata`: Other loader-provided fields such as title, description, or language are preserved.

Relationship: one usable URL entry produces zero or more LangChain `Document` objects depending on loader output. Each returned document retains source metadata; no source URL is overwritten.

## Ingestion Lifecycle

`fixed-file validation -> strict UTF-8 read -> blank-line filtering -> URL validation -> per-address WebBaseLoader call -> document collection`

A missing file terminates with `FileNotFoundError`. An existing empty/blank-only file returns an empty list. Individual malformed URLs are logged and skipped. Per-address fetch or parsing exceptions are logged with the address and do not stop later addresses.
