import json
import json5
from typing import IO, Any

def json_load(fp: IO[str], **kwargs: Any) -> Any:
    """
    Attempt to load JSON using the standard library for performance.
    Fall back to json5 if a JSONDecodeError occurs to handle JSONC features
    like comments or trailing commas.
    """
    content = fp.read()
    try:
        return json.loads(content, **kwargs)
    except json.JSONDecodeError:
        return json5.loads(content, **kwargs)
