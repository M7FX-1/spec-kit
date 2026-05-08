from __future__ import annotations

import yaml

try:
    from yaml import CSafeLoader as SafeLoader, CSafeDumper as SafeDumper
except ImportError:
    from yaml import SafeLoader, SafeDumper

try:
    from yaml import CDumper as Dumper
except ImportError:
    from yaml import Dumper

def yaml_safe_load(stream):
    """Parse the first YAML document in a stream and produce the corresponding Python object."""
    return yaml.load(stream, Loader=SafeLoader)

def yaml_safe_dump(data, stream=None, **kwargs):
    """Serialize a Python object into a YAML stream."""
    return yaml.dump(data, stream, Dumper=SafeDumper, **kwargs)

def yaml_dump(data, stream=None, **kwargs):
    """Serialize a Python object into a YAML stream using the standard Dumper."""
    return yaml.dump(data, stream, Dumper=Dumper, **kwargs)
