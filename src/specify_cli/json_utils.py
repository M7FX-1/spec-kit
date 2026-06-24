import json
import json5
from typing import Any, IO

def json_load(fp: IO[str], **kwargs: Any) -> Any:
    """
    Load JSON data with a performance fallback mechanism.
    Attempts to use the fast standard json module first.
    If that fails (due to comments, trailing commas, or UTF-8 BOM),
    falls back to the slower but more permissive json5 module.
    """
    content = fp.read()
    try:
        return json.loads(content, **kwargs)
    except json.JSONDecodeError:
        return json5.loads(content, **kwargs)
