import json
import json5
from typing import Any, IO

def json_load(fp: IO[str], **kwargs: Any) -> Any:
    """
    Attempt to load JSON using the standard (fast) library first.
    If it fails due to a JSONDecodeError (likely because of JSONC features like comments),
    fall back to the slower json5 library.
    """
    content = fp.read()
    try:
        return json.loads(content, **kwargs)
    except json.JSONDecodeError:
        return json5.loads(content, **kwargs)
