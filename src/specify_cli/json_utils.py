import json
import json5
from typing import IO, Any

def json_load(fp: IO[str] | IO[bytes], **kwargs: Any) -> Any:
    """Load JSON data, trying standard json first for speed, falling back to json5 for JSONC support."""
    content = fp.read()
    if isinstance(content, bytes):
        content = content.decode('utf-8')

    try:
        return json.loads(content, **kwargs)
    except json.JSONDecodeError:
        return json5.loads(content, **kwargs)
