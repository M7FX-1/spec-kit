from __future__ import annotations

import json
import json5
from typing import IO, Any

def json_load(stream: IO[str] | IO[bytes]) -> Any:
    """
    Load JSON from a stream, using standard json for speed,
    with a fallback to json5 for JSONC (comments, trailing commas).

    This provides a significant performance improvement since json is written in C
    and json5 is pure Python, while still maintaining full compatibility with
    config files that might use JSONC features.
    """
    try:
        return json.load(stream)
    except json.JSONDecodeError:
        # Fallback to json5 if the standard json module fails to parse
        # This handles comments, trailing commas, and unquoted keys.
        stream.seek(0)
        return json5.load(stream)
