"""JSON utilities leveraging fast standard json with json5 fallback for JSONC."""

import json
import json5
from typing import Any, IO


def json_load(fp: IO[Any] | IO[str]) -> Any:
    """Safely load JSON data using the fastest available loader.
    Attempts standard json first, falling back to json5 for JSONC support.
    """
    try:
        # Save position in case we need to fallback
        pos = fp.tell()
        try:
            return json.load(fp)
        except json.JSONDecodeError:
            # Revert to original position and try json5 (for comments, trailing commas, etc)
            fp.seek(pos)
            return json5.load(fp)
    except (AttributeError, OSError):
        # Fallback if tell/seek aren't supported
        content = fp.read()
        try:
            return json.loads(content)
        except json.JSONDecodeError:
            return json5.loads(content)
