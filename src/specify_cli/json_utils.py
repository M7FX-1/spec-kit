"""JSON utilities for performance and compatibility."""

import json
import json5
from typing import Any, IO

def json_load(fp: IO[str], **kwargs: Any) -> Any:
    """
    Attempt to load JSON using the fast standard library `json` module first.
    Fall back to the slower `json5` module if a JSONDecodeError occurs
    (which handles JSONC features like comments and UTF-8 BOMs).
    """
    content = fp.read()
    try:
        return json.loads(content, **kwargs)
    except json.JSONDecodeError:
        return json5.loads(content, **kwargs)

def json_loads(s: str | bytes | bytearray, **kwargs: Any) -> Any:
    """
    Attempt to load JSON string using the standard library `json` module first.
    Fall back to the slower `json5` module if a JSONDecodeError occurs.
    """
    try:
        return json.loads(s, **kwargs)
    except json.JSONDecodeError:
        return json5.loads(s, **kwargs)
