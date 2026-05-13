from __future__ import annotations

import yaml

try:
    from yaml import CSafeLoader as SafeLoader, CSafeDumper as SafeDumper
except ImportError:
    from yaml import SafeLoader, SafeDumper

def yaml_safe_load(stream):
    """
    Load YAML safely using C-based loader if available for better performance.
    """
    return yaml.load(stream, Loader=SafeLoader)

def yaml_safe_dump(data, stream=None, **kwds):
    """
    Dump YAML safely using C-based dumper if available for better performance.
    """
    return yaml.dump(data, stream, Dumper=SafeDumper, **kwds)

def yaml_dump(data, stream=None, **kwds):
    """
    Dump YAML using C-based dumper if available for better performance.
    """
    # Use SafeDumper for consistency and safety, standard yaml.dump uses Dumper
    return yaml.dump(data, stream, Dumper=SafeDumper, **kwds)
