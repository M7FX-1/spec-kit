## 2024-05-19 - Fast YAML Loading using C Extensions in PyYAML
**Learning:** PyYAML's default `safe_load` and `safe_dump` are written in pure Python. When the `libyaml` C library is available, PyYAML provides `CSafeLoader` and `CSafeDumper` which offer significantly faster YAML parsing and serialization. This is a critical performance detail in IO-bound CLI tools that heavily rely on parsing configuration files and manifests (like Spec Kit).
**Action:** Created `src/specify_cli/yaml_utils.py` to transparently select the fastest available YAML loaders and dumpers, gracefully falling back to pure Python if C extensions are unavailable. Always use these custom utility functions over `yaml.safe_load`/`yaml.safe_dump` directly.

## 2024-06-28 - Fast JSON Loading with JSONC Fallback
**Learning:** The `json5` library is extremely slow compared to the standard `json` module, taking over 200x longer to parse the same payload. The codebase previously used `json5.load()` indiscriminately to support JSONC features like comments and trailing commas in configuration files.
**Action:** Implemented `src/specify_cli/json_utils.py` with a `json_load` function that attempts standard `json.loads()` first, only falling back to `json5.loads()` when a `json.JSONDecodeError` is caught. This delivers the speed of the C-backed standard library for valid JSON while maintaining support for JSONC.
