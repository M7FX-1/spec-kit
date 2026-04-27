import yaml
try:
    from yaml import CSafeLoader as SafeLoader
except ImportError:
    from yaml import SafeLoader

def yaml_safe_load(stream):
    """
    Load YAML safely using the faster C-based CSafeLoader if available.
    """
    return yaml.load(stream, Loader=SafeLoader)
