import yaml

try:
    from yaml import CSafeLoader as SafeLoader, CSafeDumper as SafeDumper
except ImportError:
    from yaml import SafeLoader, SafeDumper

def yaml_safe_load(stream):
    """Load YAML using the C-based loader if available for better performance."""
    return yaml.load(stream, Loader=SafeLoader)

def yaml_safe_dump(data, stream=None, **kwargs):
    """Dump YAML safely using the C-based dumper if available for better performance."""
    return yaml.dump(data, stream=stream, Dumper=SafeDumper, **kwargs)

def yaml_dump(data, stream=None, **kwargs):
    """Dump YAML using the C-based dumper if available for better performance."""
    return yaml.dump(data, stream=stream, Dumper=SafeDumper, **kwargs)
