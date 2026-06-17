import json
import json5

def json_load(fp):
    """
    Performance optimized JSON loader.
    Attempts to use the fast standard `json` module first.
    Falls back to `json5` only if parsing fails (e.g. due to comments or BOM).
    """
    content = fp.read()
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return json5.loads(content)
