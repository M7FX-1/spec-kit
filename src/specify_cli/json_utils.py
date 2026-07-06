import json
import json5
from typing import Any, IO

def json_load(fp: IO[str], **kwargs: Any) -> Any:
    """
    Load JSON data from a file-like object, falling back to json5 if standard
    JSON parsing fails (e.g., due to comments or trailing commas in JSONC).
    """
    try:
        pos = fp.tell()
        return json.load(fp, **kwargs)
    except json.JSONDecodeError:
        fp.seek(pos)
        return json5.load(fp, **kwargs)
