## 2024-05-10 - Fast C-based YAML Parsing
**Learning:** Default Python `yaml` package loads using pure Python implementations unless `CSafeLoader` or `CSafeDumper` are used, which are significantly faster (nearly 90% improvement measured).
**Action:** When working on CLI scripts, always try to use the C-based YAML wrappers if available, and establish centralized wrappers for `yaml_safe_load` and `yaml_safe_dump` to capture the C extensions conditionally.
