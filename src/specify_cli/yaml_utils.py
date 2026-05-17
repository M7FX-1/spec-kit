"""
YAML utility functions using C-based loaders/dumpers for better performance.
"""

import yaml

try:
    from yaml import CSafeLoader as SafeLoader
    from yaml import CSafeDumper as SafeDumper
    from yaml import CDumper as Dumper
except ImportError:
    from yaml import SafeLoader, SafeDumper, Dumper

def yaml_safe_load(stream):
    """Parse the first YAML document in a stream using a C-based safe loader if available."""
    return yaml.load(stream, Loader=SafeLoader)

def yaml_safe_dump(data, stream=None, **kwargs):
    """Serialize a Python object into a YAML stream using a C-based safe dumper if available."""
    return yaml.dump(data, stream, Dumper=SafeDumper, **kwargs)

def yaml_dump(data, stream=None, **kwargs):
    """Serialize a Python object into a YAML stream using a C-based dumper if available."""
    return yaml.dump(data, stream, Dumper=Dumper, **kwargs)
