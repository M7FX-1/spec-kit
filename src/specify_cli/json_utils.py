"""JSON utilities for specify_cli.

Provides a fast JSON loader that attempts standard `json` first,
falling back to `json5` for JSONC features (comments, BOM, trailing commas).
"""

import json
import json5


def json_load(fp, **kwargs):
    """Load JSON from a file-like object.

    Attempts to use the fast standard library `json` module first.
    If a JSONDecodeError occurs (e.g., due to comments or a BOM),
    it falls back to the slower but more permissive `json5` module.
    """
    content = fp.read()
    try:
        return json.loads(content, **kwargs)
    except json.JSONDecodeError:
        return json5.loads(content, **kwargs)
