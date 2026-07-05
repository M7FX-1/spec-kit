import json
import json5
from typing import IO, Any

def json_load(fp: IO[str]) -> Any:
    """
    Load JSON data from a file-like object with a performance fallback.
    It attempts to use the fast standard json module first. If it encounters a JSONDecodeError
    (likely due to JSONC features like comments or trailing commas), it falls back to the slower json5 module.
    """
    content = fp.read()
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return json5.loads(content)
