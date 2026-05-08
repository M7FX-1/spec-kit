## 2024-05-08 - Use Custom YAML Utils
**Learning:** PyYAML's `yaml.safe_load` and `yaml.safe_dump` use pure-Python loaders and dumpers by default, which are significantly slower than the C-based alternatives (`CSafeLoader`, `CSafeDumper`).
**Action:** Created `src/specify_cli/yaml_utils.py` and replaced all instances of `yaml.safe_load` and `yaml.safe_dump` with custom `yaml_safe_load` and `yaml_safe_dump` functions to leverage the C-based implementations when available.
