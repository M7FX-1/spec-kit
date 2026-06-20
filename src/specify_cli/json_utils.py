import json
import json5
from typing import IO, Any

def json_load(fp: IO[Any], **kwargs: Any) -> Any:
    """
    Load JSON from a file pointer with a performance fallback mechanism.
    Attempts to use the fast standard library `json` module first.
    Falls back to `json5` if a JSONDecodeError occurs (e.g., due to comments,
    trailing commas, or UTF-8 BOMs).
    """
    pos = fp.tell()
    try:
        return json.load(fp, **kwargs)
    except json.JSONDecodeError:
        fp.seek(pos)
        return json5.load(fp, **kwargs)
