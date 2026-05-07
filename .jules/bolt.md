## 2025-05-07 - Switched to PyYAML C-extensions
**Learning:** Standard `yaml.safe_load` and `yaml.safe_dump` can be quite slow for large or repeated YAML files. PyYAML includes `CSafeLoader` and `CSafeDumper` written in C, which are up to 10x faster.
**Action:** Replaced standard YAML functions with `yaml_safe_load`, `yaml_safe_dump`, and `yaml_dump` from a new `yaml_utils.py` module in the entire codebase, catching exceptions appropriately. Tests confirm they pass without issue and show dramatic speedups in our benchmark.
