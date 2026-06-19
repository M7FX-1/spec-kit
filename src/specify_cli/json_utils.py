import json
import json5

def json_load(fp):
    """
    Load JSON from a file-like object.

    Optimization: The standard `json5` library is significantly slower than the standard
    library `json` module. This function implements a performance fallback mechanism:
    it reads the file into memory and attempts to use `json.loads()` first, falling back to
    `json5.loads()` only on JSONDecodeError (e.g., to handle JSONC features like comments
    or UTF-8 BOMs). This approach avoids issues with non-seekable streams.
    """
    content = fp.read()
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return json5.loads(content)

def json_loads(s):
    """
    Load JSON from a string.

    Optimization: Attempts to use the much faster standard library `json` module first.
    Falls back to `json5` if a JSONDecodeError occurs.
    """
    try:
        return json.loads(s)
    except json.JSONDecodeError:
        return json5.loads(s)
