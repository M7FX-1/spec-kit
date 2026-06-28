import json
import json5
from typing import Any, IO

def json_load(fp: IO[str], **kwargs: Any) -> Any:
    """
    Attempt to load JSON using the fast standard library `json.load()`.
    Fallback to the slower `json5.load()` if a JSONDecodeError occurs
    (to support JSONC features like comments, trailing commas, or UTF-8 BOMs).
    """
    content = fp.read()
    try:
        return json.loads(content, **kwargs)
    except json.JSONDecodeError:
        return json5.loads(content, **kwargs)
