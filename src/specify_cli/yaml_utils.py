from __future__ import annotations

import yaml

# Performance Optimization:
# By default, pyyaml uses pure Python implementations for parsing and emitting YAML.
# This can be a bottleneck, especially when dealing with large YAML files.
# By attempting to import the C-based loaders and dumpers (CSafeLoader, CSafeDumper, CDumper),
# which are backed by libyaml, we can achieve significantly faster performance.
# If the C extensions are not available in the environment, it gracefully falls back
# to the standard Python implementations.
try:
    from yaml import CSafeLoader as SafeLoader
    from yaml import CSafeDumper as SafeDumper
    from yaml import CDumper as Dumper
except ImportError:
    from yaml import SafeLoader, SafeDumper, Dumper


def yaml_safe_load(stream):
    """
    Optimized wrapper for yaml.safe_load.
    """
    return yaml.load(stream, Loader=SafeLoader)


def yaml_safe_dump(data, stream=None, **kwargs):
    """
    Optimized wrapper for yaml.safe_dump.
    """
    return yaml.dump(data, stream, Dumper=SafeDumper, **kwargs)


def yaml_dump(data, stream=None, **kwargs):
    """
    Optimized wrapper for yaml.dump.
    """
    return yaml.dump(data, stream, Dumper=Dumper, **kwargs)
