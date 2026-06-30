import json
import json5
from typing import IO, Any

def json_load(fp: IO[str], **kwargs: Any) -> Any:
    """
    Load JSON from a file pointer with a fast path for standard JSON.
    Falls back to json5 (slower) if JSONDecodeError occurs (e.g. comments, trailing commas, BOM).
    """
    try:
        # Try fast standard JSON first
        return json.load(fp, **kwargs)
    except json.JSONDecodeError:
        # Reset file pointer and fallback to json5 which supports JSONC
        fp.seek(0)
        return json5.load(fp, **kwargs)
