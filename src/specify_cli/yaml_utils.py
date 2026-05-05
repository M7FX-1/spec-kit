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
    """Parse a YAML stream safely."""
    return yaml.load(stream, Loader=SafeLoader)

def yaml_safe_dump(data, stream=None, **kwargs):
    """Serialize a Python object into a YAML stream safely."""
    return yaml.dump(data, stream, Dumper=SafeDumper, **kwargs)

def yaml_dump(data, stream=None, **kwargs):
    """Serialize a Python object into a YAML stream."""
    return yaml.dump(data, stream, Dumper=Dumper, **kwargs)
