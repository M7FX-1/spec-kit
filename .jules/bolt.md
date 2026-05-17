## 2024-05-17 - YAML parsing performance
**Learning:** Python's default `yaml.safe_load` and `yaml.safe_dump` are implemented in pure Python and can be significantly slower than their C-based equivalents (`CSafeLoader`, `CSafeDumper`), especially on large files.
**Action:** Replace direct calls to `yaml.safe_load`, `yaml.safe_dump`, and `yaml.dump` with custom wrappers that utilize the C-based loaders/dumpers (e.g., in `specify_cli.yaml_utils`).
