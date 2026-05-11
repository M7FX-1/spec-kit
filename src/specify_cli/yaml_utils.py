import yaml

def yaml_safe_load(stream):
    """
    Load YAML safely and quickly using CSafeLoader if available.
    Falls back to regular SafeLoader.
    """
    try:
        from yaml import CSafeLoader as Loader
    except ImportError:
        from yaml import SafeLoader as Loader
    return yaml.load(stream, Loader=Loader)

def yaml_dump(data, stream=None, **kwds):
    """
    Dump YAML quickly using CSafeDumper if available.
    Falls back to regular SafeDumper.
    """
    try:
        from yaml import CSafeDumper as Dumper
    except ImportError:
        from yaml import SafeDumper as Dumper

    # Set default kwds that are common in our codebase if not provided
    if "default_flow_style" not in kwds:
        kwds["default_flow_style"] = False
    if "sort_keys" not in kwds:
        kwds["sort_keys"] = False
    if "allow_unicode" not in kwds:
        kwds["allow_unicode"] = True

    return yaml.dump(data, stream, Dumper=Dumper, **kwds)
