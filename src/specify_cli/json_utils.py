import json
import json5

def json_load(fp, **kwargs):
    """
    Load JSON from a file pointer.
    Optimized to try standard `json.load` first for speed,
    falling back to `json5.load` if it fails (e.g. for JSONC comments or trailing commas).
    """
    # Read the file content once to avoid seeking issues on fallback
    content = fp.read()
    try:
        return json.loads(content, **kwargs)
    except json.JSONDecodeError:
        return json5.loads(content, **kwargs)

def json_loads(s, **kwargs):
    """
    Load JSON from a string.
    Optimized to try standard `json.loads` first for speed,
    falling back to `json5.loads` if it fails.
    """
    try:
        return json.loads(s, **kwargs)
    except json.JSONDecodeError:
        return json5.loads(s, **kwargs)
