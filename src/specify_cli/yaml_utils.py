import yaml
from yaml.error import YAMLError

# Try to use C implementation if available (much faster)
try:
    from yaml import CSafeLoader as SafeLoader, CSafeDumper as SafeDumper
except ImportError:
    from yaml import SafeLoader, SafeDumper

def yaml_safe_load(stream):
    """Parse the first YAML document in a stream and produce the corresponding Python object."""
    return yaml.load(stream, Loader=SafeLoader)

def yaml_safe_dump(data, stream=None, **kwds):
    """Serialize a Python object into a YAML stream. Produce only standard YAML tags."""
    kwds.setdefault('Dumper', SafeDumper)
    return yaml.dump(data, stream, **kwds)

def yaml_dump(data, stream=None, **kwds):
    """Serialize a Python object into a YAML stream."""
    # Note: CSafeDumper is safe to use for general dumping as well,
    # it just prevents emitting custom tags. For a CLI tool config/presets,
    # SafeDumper is usually what we want anyway.
    kwds.setdefault('Dumper', SafeDumper)
    return yaml.dump(data, stream, **kwds)
