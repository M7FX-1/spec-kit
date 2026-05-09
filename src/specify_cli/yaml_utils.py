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
    return yaml.load(stream, Loader=SafeLoader)

def yaml_safe_dump(*args, **kwargs):
    kwargs.setdefault('Dumper', SafeDumper)
    return yaml.dump(*args, **kwargs)

def yaml_dump(*args, **kwargs):
    kwargs.setdefault('Dumper', Dumper)
    return yaml.dump(*args, **kwargs)
