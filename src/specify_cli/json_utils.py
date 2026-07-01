import json
import json5
from typing import IO, Any

def json_load(fp: IO[str] | IO[bytes]) -> Any:
    """
    Load JSON data from a file-like object, prioritizing standard `json` for performance.

    Falls back to `json5` to support JSONC (JSON with comments, trailing commas) or files
    with UTF-8 BOM if the standard `json.load()` encounters a decoding error.
    """
    # Read the content so we can retry if needed
    content = fp.read()

    try:
        # Standard json is significantly faster
        return json.loads(content)
    except json.JSONDecodeError:
        # Fall back to json5 to handle JSONC features (comments, trailing commas)
        return json5.loads(content)
