"""JSON utilities to optimize loading performance while supporting JSONC features."""

import json
import json5
from typing import Any, IO

def json_load(fp: IO[str], **kwargs: Any) -> Any:
    """Load JSON file with fallback to json5 for JSONC (comments/trailing commas)."""
    # Read the file content once since we might need to try parsing it twice
    content = fp.read()
    try:
        # Standard json is significantly faster but strictly adheres to JSON spec
        return json.loads(content, **kwargs)
    except json.JSONDecodeError:
        # Fallback to json5 for files with comments, trailing commas, or UTF-8 BOMs
        return json5.loads(content, **kwargs)
