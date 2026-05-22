## 2024-05-19 - Fast YAML Loading using C Extensions in PyYAML
**Learning:** PyYAML's default `safe_load` and `safe_dump` are written in pure Python. When the `libyaml` C library is available, PyYAML provides `CSafeLoader` and `CSafeDumper` which offer significantly faster YAML parsing and serialization. This is a critical performance detail in IO-bound CLI tools that heavily rely on parsing configuration files and manifests (like Spec Kit).
**Action:** Created `src/specify_cli/yaml_utils.py` to transparently select the fastest available YAML loaders and dumpers, gracefully falling back to pure Python if C extensions are unavailable. Always use these custom utility functions over `yaml.safe_load`/`yaml.safe_dump` directly.

## 2026-05-22 - Regex Compilation Overhead in Inner Loops
**Learning:** Compiling regex patterns using `re.compile` inside functions that are called thousands of times (like `process_template` and `rewrite_project_relative_paths`) introduces a measurable performance bottleneck (~4% total runtime in the test suite). The overhead is significant even for simple patterns.
**Action:** Extract frequently used regex compilations to module-level constants (e.g., `_MEMORY_PATTERN`). For parameterized regexes, use a `@functools.lru_cache` decorated helper function to avoid recompilation overhead while maintaining flexibility.
