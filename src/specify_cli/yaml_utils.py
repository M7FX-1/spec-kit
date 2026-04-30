from __future__ import annotations

import yaml

# Performance optimization: use CSafeLoader/CSafeDumper if available, which are 5-10x faster
# C loaders are standard in PyYAML but depend on system-level libyaml being installed during pip install.

try:
    from yaml import CSafeLoader as _SafeLoader
except ImportError:
    from yaml import SafeLoader as _SafeLoader

try:
    from yaml import CSafeDumper as _SafeDumper
except ImportError:
    from yaml import SafeDumper as _SafeDumper

try:
    from yaml import CDumper as _Dumper
except ImportError:
    from yaml import Dumper as _Dumper


def yaml_safe_load(stream):
    """
    Parse the first YAML document in a stream and produce the corresponding Python object.
    Uses the C-based CSafeLoader if available for significantly better performance.
    """
    return yaml.load(stream, Loader=_SafeLoader)


def yaml_safe_dump(data, stream=None, **kwargs):
    """
    Serialize a Python object into a YAML stream.
    Produce only basic YAML tags.
    Uses the C-based CSafeDumper if available for significantly better performance.
    """
    return yaml.dump(data, stream, Dumper=_SafeDumper, **kwargs)


def yaml_dump(data, stream=None, **kwargs):
    """
    Serialize a Python object into a YAML stream.
    If stream is None, return the produced string instead.
    Uses the C-based CDumper if available for significantly better performance.
    """
    return yaml.dump(data, stream, Dumper=_Dumper, **kwargs)
