# Text Loader Contract

## Entry Point

`load_text_files(directory: Path = Path("data/text")) -> list[Document]`

The callable belongs in `src/loaders/text_loader.py`, is imported as
`loaders.text_loader`, and is intended for reuse by the project's document-processing and
RAG modules.

## Input

- `directory` identifies the folder to scan. The default is `data/text/` relative to the process working directory.
- The directory must exist and be readable.
- Only regular direct-child files with a `.txt` suffix are considered; suffix matching is case-insensitive.

## Successful Result

- Return documents in deterministic filename order.
- Each result is a LangChain Core `Document` with its text in `page_content` and a `metadata["source"]` string identifying the input path.
- Text is decoded as strict UTF-8. Encoding autodetection and replacement characters are not used.
- Empty and whitespace-only files are omitted and produce a source-specific warning.

## Failure Behavior

- A missing directory raises `FileNotFoundError` naming the requested directory. A path that exists but is not a directory raises `NotADirectoryError`.
- A file that cannot be read or decoded is omitted, and a source-specific warning includes the failure reason. Other valid files continue to load.
- Directory enumeration errors propagate to the caller; they are not converted into a successful empty result.
- A present directory with no matching files returns an empty list.

## Side Effects

The loader reads local files and emits warnings through the module logger for skipped empty or unreadable files. It does not modify source files, recurse into subdirectories, call remote services, or perform chunking, embedding, or retrieval.
