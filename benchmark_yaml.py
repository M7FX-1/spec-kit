import yaml
import time

def yaml_safe_load_c(stream):
    try:
        from yaml import CSafeLoader as Loader
    except ImportError:
        from yaml import SafeLoader as Loader
    return yaml.load(stream, Loader=Loader)

# Generate a large yaml string
data = {"items": [{"id": i, "name": f"item_{i}", "tags": ["tag1", "tag2", "tag3"], "active": i % 2 == 0} for i in range(10000)]}
yaml_str = yaml.dump(data)

# Benchmark standard safe_load
t0 = time.time()
for _ in range(10):
    yaml.safe_load(yaml_str)
t1 = time.time()
print(f"Standard safe_load: {t1 - t0:.4f}s")

# Benchmark CSafeLoader
t0 = time.time()
for _ in range(10):
    yaml_safe_load_c(yaml_str)
t1 = time.time()
print(f"CSafeLoader: {t1 - t0:.4f}s")
