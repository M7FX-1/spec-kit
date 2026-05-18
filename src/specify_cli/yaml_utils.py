import yaml

try:
    from yaml import CSafeLoader as SafeLoader
    from yaml import CSafeDumper as SafeDumper
except ImportError:
    from yaml import SafeLoader
    from yaml import SafeDumper

try:
    from yaml import CDumper as Dumper
except ImportError:
    from yaml import Dumper

def yaml_safe_load(stream):
    return yaml.load(stream, Loader=SafeLoader)

def yaml_safe_dump(data, stream=None, **kwds):
    return yaml.dump(data, stream, Dumper=SafeDumper, **kwds)

def yaml_dump(data, stream=None, **kwds):
    return yaml.dump(data, stream, Dumper=Dumper, **kwds)
