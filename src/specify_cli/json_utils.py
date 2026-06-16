import json
import json5
from typing import IO, Any

def json_load(fp: IO[Any], **kwargs: Any) -> Any:
    """Load JSON from a file-like object, with a fast path using the standard json module.

    The json5 library is significantly slower than the standard json module.
    This function implements a performance fallback mechanism: it attempts json.load() first,
    and falls back to json5.load() on JSONDecodeError to handle JSONC features like comments or UTF-8 BOMs.
    """
    try:
        # Fast path using standard json
        # Record the current position in case we need to rewind
        pos = fp.tell()
        return json.load(fp, **kwargs)
    except (json.JSONDecodeError, UnicodeDecodeError):
        # Rewind and fallback to json5 for JSONC support (comments, trailing commas, BOM)
        fp.seek(pos)
        return json5.load(fp, **kwargs)
