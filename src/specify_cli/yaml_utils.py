from __future__ import annotations

import yaml

try:
    from yaml import CSafeLoader as SafeLoader, CSafeDumper as SafeDumper
except ImportError:
    from yaml import SafeLoader, SafeDumper

def yaml_safe_load(stream):
    """Load YAML stream safely using fast C-based loader if available."""
    return yaml.load(stream, Loader=SafeLoader)

def yaml_safe_dump(data, stream=None, **kwargs):
    """Dump YAML safely using fast C-based dumper if available."""
    return yaml.dump(data, stream, Dumper=SafeDumper, **kwargs)

def yaml_dump(data, stream=None, **kwargs):
    """Dump YAML using fast C-based dumper if available."""
    return yaml.dump(data, stream, Dumper=SafeDumper, **kwargs)
