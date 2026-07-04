import json
import json5
import typing

def json_load(fp: typing.IO[str]) -> typing.Any:
    """
    Performance fallback mechanism for JSON loading.
    Attempts to use the fast standard library `json.loads` first.
    If it fails due to JSONC features (comments, trailing commas, BOM),
    it falls back to `json5.loads`.
    """
    content = fp.read()
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return json5.loads(content)
