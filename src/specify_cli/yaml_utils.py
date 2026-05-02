from __future__ import annotations

import yaml

try:
    from yaml import CSafeDumper as SafeDumper
    from yaml import CSafeLoader as SafeLoader
    from yaml import CDumper as Dumper
except ImportError:
    from yaml import SafeDumper, SafeLoader, Dumper


def yaml_safe_load(stream):
    """
    Parse the first YAML document in a stream and produce the corresponding Python object.
    Uses CSafeLoader if available for performance.
    """
    return yaml.load(stream, Loader=SafeLoader)


def yaml_safe_dump(data, stream=None, **kwds):
    """
    Serialize a Python object into a YAML stream.
    Produce only basic YAML tags.
    Uses CSafeDumper if available for performance.
    """
    return yaml.dump(data, stream, Dumper=SafeDumper, **kwds)


def yaml_dump(data, stream=None, **kwds):
    """
    Serialize a Python object into a YAML stream.
    If stream is None, return the produced string instead.
    Uses CDumper if available for performance.
    """
    return yaml.dump(data, stream, Dumper=Dumper, **kwds)
