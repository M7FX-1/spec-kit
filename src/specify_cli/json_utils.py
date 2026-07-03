"""JSON utilities leveraging the standard library for better performance."""

import json
import json5
from typing import Any, IO


def json_load(f: IO[str]) -> Any:
    """Load JSON data from a file, falling back to json5 for JSONC support.

    Attempts to parse using the much faster standard library `json` module first.
    If that fails due to a `json.JSONDecodeError` (e.g., from comments or a UTF-8 BOM),
    it rewinds the file stream and falls back to `json5.load()`.
    """
    pos = f.tell()
    try:
        return json.load(f)
    except json.JSONDecodeError:
        f.seek(pos)
        return json5.load(f)
