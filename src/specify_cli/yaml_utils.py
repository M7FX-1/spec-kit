from __future__ import annotations

import yaml

try:
    from yaml import CSafeLoader as SafeLoader
    from yaml import CSafeDumper as SafeDumper
    from yaml import CDumper as Dumper
except ImportError:
    from yaml import SafeLoader
    from yaml import SafeDumper
    from yaml import Dumper

def yaml_safe_load(stream):
    """Parse the first YAML document in a stream and produce the corresponding Python object."""
    return yaml.load(stream, Loader=SafeLoader)

def yaml_safe_dump(data, stream=None, **kwds):
    """Serialize a Python object into a YAML stream."""
    return yaml.dump(data, stream, Dumper=SafeDumper, **kwds)

def yaml_dump(data, stream=None, **kwds):
    """Serialize a Python object into a YAML stream (allows arbitrary objects)."""
    return yaml.dump(data, stream, Dumper=Dumper, **kwds)
