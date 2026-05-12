## 2024-05-12 - PyYAML C-extensions
**Learning:** PyYAML's pure Python implementation is slow. Using C-based loaders (`CSafeLoader`, `CSafeDumper`, `CDumper`) offers a significant speedup.
**Action:** When handling large or frequent YAML files, wrap `yaml.safe_load`, `yaml.safe_dump`, and `yaml.dump` to attempt loading the C-based extensions, falling back gracefully to Python equivalents if unavailable.
