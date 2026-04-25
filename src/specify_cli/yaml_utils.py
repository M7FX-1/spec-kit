import yaml

try:
    from yaml import CSafeLoader as _SafeLoader
except ImportError:
    from yaml import SafeLoader as _SafeLoader

def yaml_safe_load(stream):
    """
    Safely load YAML from a stream or string, using the fast C-based CSafeLoader
    if available, falling back to the standard SafeLoader otherwise.
    """
    return yaml.load(stream, Loader=_SafeLoader)
