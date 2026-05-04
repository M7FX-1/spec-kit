## 2024-05-04 - C-based YAML Parsing
**Learning:** Pure Python `yaml.safe_load()` and `yaml.dump()` can be extremely slow on large config and workflow files. Switching to `yaml.CSafeLoader` and `yaml.CSafeDumper` significantly speeds up YAML parsing and dumping, reducing CLI startup and execution times.
**Action:** Created `src/specify_cli/yaml_utils.py` with custom `yaml_safe_load`, `yaml_safe_dump`, and `yaml_dump` functions using C-loaders/dumpers and migrated all `.py` files to use them.
