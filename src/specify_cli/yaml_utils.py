from __future__ import annotations

import yaml
from typing import Any, IO, Union

try:
    from yaml import CSafeLoader as SafeLoader, CSafeDumper as SafeDumper, CDumper as Dumper
except ImportError:
    from yaml import SafeLoader, SafeDumper, Dumper


def yaml_safe_load(stream: Union[str, bytes, IO[str], IO[bytes]]) -> Any:
    """
    Parse the first YAML document in a stream and produce the corresponding Python object.
    Uses CSafeLoader if available for performance.
    """
    return yaml.load(stream, Loader=SafeLoader)


def yaml_safe_dump(data: Any, stream: IO[Any] | None = None, **kwds: Any) -> Any:
    """
    Serialize a Python object into a YAML stream.
    Produce only basic YAML tags.
    Uses CSafeDumper if available for performance.
    """
    return yaml.dump(data, stream, Dumper=SafeDumper, **kwds)


def yaml_dump(data: Any, stream: IO[Any] | None = None, **kwds: Any) -> Any:
    """
    Serialize a Python object into a YAML stream.
    If stream is None, return the produced string instead.
    Uses CDumper if available for performance.
    """
    return yaml.dump(data, stream, Dumper=Dumper, **kwds)
