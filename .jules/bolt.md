## 2024-05-02 - Initial Setup
**Learning:** Initial setup of Bolt's journal.
**Action:** Use this file to record critical performance learnings in the specify-cli codebase.
## 2024-05-02 - PyYAML Performance Bottleneck
**Learning:** Standard PyYAML parsing without C-based extensions (`yaml.safe_load`) acts as a massive performance bottleneck when reading numerous or large configuration files.
**Action:** Use custom wrappers from `src/specify_cli/yaml_utils.py` that prefer `CSafeLoader` and `CSafeDumper` for significant parse speed optimizations. Keep `import yaml` when catching exceptions like `yaml.YAMLError`.
