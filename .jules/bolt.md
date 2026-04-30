## 2024-04-30 - YAML Parsing Performance
**Learning:** The Python `yaml` package's default `safe_load` and `safe_dump` are quite slow compared to their C extensions (`CSafeLoader` and `CSafeDumper`). The current codebase heavily relies on standard `yaml.safe_load` and `yaml.safe_dump` across many files.
**Action:** Implement a `yaml_utils.py` module to wrap standard YAML loading/dumping with a fallback to `CSafeLoader`/`CSafeDumper` if available, and replace all instances of `yaml.safe_load` and `yaml.safe_dump` in the codebase.
