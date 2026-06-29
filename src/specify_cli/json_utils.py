"""JSON utilities with performance fallback mechanisms."""

import json
import json5
from typing import Any, IO

def json_load(fp: IO[str], **kwargs: Any) -> Any:
    """
    Safely load JSON data, trying the fast standard json module first,
    and falling back to the slower json5 module if decoding fails
    (e.g., due to comments or trailing commas).
    """
    content = fp.read()
    try:
        return json.loads(content, **kwargs)
    except json.JSONDecodeError:
        return json5.loads(content, **kwargs)
