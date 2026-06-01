## 2024-05-19 - Fast YAML Loading using C Extensions in PyYAML
**Learning:** PyYAML's default `safe_load` and `safe_dump` are written in pure Python. When the `libyaml` C library is available, PyYAML provides `CSafeLoader` and `CSafeDumper` which offer significantly faster YAML parsing and serialization. This is a critical performance detail in IO-bound CLI tools that heavily rely on parsing configuration files and manifests (like Spec Kit).
**Action:** Created `src/specify_cli/yaml_utils.py` to transparently select the fastest available YAML loaders and dumpers, gracefully falling back to pure Python if C extensions are unavailable. Always use these custom utility functions over `yaml.safe_load`/`yaml.safe_dump` directly.

## 2024-05-19 - Fast JSON Parsing via Fallback
**Learning:** The `json5` library supports JSONC features like comments but is significantly slower than the standard `json` module. Relying on `json5.load()` for all files incurs a massive performance penalty.
**Action:** Implemented a fallback mechanism where `json.load()` is attempted first. If a `json.JSONDecodeError` occurs (e.g., due to comments), the file pointer is reset (`f.seek(0)`) and `json5.load()` is used as a fallback.
