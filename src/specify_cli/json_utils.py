import json
import json5
from typing import Any, IO

def json_load(fp: IO[str], **kwargs: Any) -> Any:
    """
    Load JSON from a file-like object.
    Attempts to use standard library json for performance,
    falling back to json5 for JSONC (comments, trailing commas) or BOM support.
    """
    # Need to save the original position to seek back if json.load fails
    pos = fp.tell()
    try:
        return json.load(fp, **kwargs)
    except json.JSONDecodeError:
        fp.seek(pos)
        return json5.load(fp, **kwargs)
