# URL Loader Contract

## Entry Point

`load_url_documents(url_file: Path = Path("data/web/urls.txt")) -> list[Document]`

The callable belongs in `src/loaders/url_loader.py` and is intended for reuse by application
orchestration. The default value is fixed to the project's single URL-list file.

## Input

- `url_file` identifies the URL-list file. The public default is `data/web/urls.txt`.
- The file is decoded as strict UTF-8.
- Only nonblank lines are considered. Each line is stripped and must contain one absolute HTTP or
  HTTPS URL with a host.
- No directory discovery or alternate URL files are read.

## Successful Result

- Return documents for usable URLs in listed order.
- Every returned document preserves source metadata supplied by `WebBaseLoader`; `metadata["source"]`
  identifies the URL.
- Duplicate addresses remain separate entries and are processed separately.
- An empty or blank-only file returns an empty list and does not construct or invoke a loader.

## Failure Behavior

- A missing file raises `FileNotFoundError` naming `data/web/urls.txt` or the supplied file path.
- An invalid UTF-8 file produces a source-specific decoding error and no successful documents.
- A malformed URL is logged with the line/address and skipped.
- A fetch or parsing exception for one address is logged with that address and skipped; later URLs
  continue to load.
- The file or URL list is not silently treated as successful when the file is missing.

## Side Effects

The loader reads one local file and performs network requests for each valid URL. It logs malformed
or failed addresses, does not cache or persist results, and does not perform splitting, embedding,
vector storage, or RAG orchestration.
