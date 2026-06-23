"""JSON utilities for high-performance loading with JSONC fallback."""
import json
import json5
from typing import IO, Any

def json_load(f: IO[str]) -> Any:
    """Load JSON data using the standard json module, falling back to json5 on error."""
    pos = f.tell()
    try:
        return json.load(f)
    except json.JSONDecodeError:
        f.seek(pos)
        return json5.load(f)
