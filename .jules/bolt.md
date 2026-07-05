## 2024-05-19 - Fast YAML Loading using C Extensions in PyYAML
**Learning:** PyYAML's default `safe_load` and `safe_dump` are written in pure Python. When the `libyaml` C library is available, PyYAML provides `CSafeLoader` and `CSafeDumper` which offer significantly faster YAML parsing and serialization. This is a critical performance detail in IO-bound CLI tools that heavily rely on parsing configuration files and manifests (like Spec Kit).
**Action:** Created `src/specify_cli/yaml_utils.py` to transparently select the fastest available YAML loaders and dumpers, gracefully falling back to pure Python if C extensions are unavailable. Always use these custom utility functions over `yaml.safe_load`/`yaml.safe_dump` directly.

## 2024-07-05 - Fast JSON Loading with JSON5 Fallback
**Learning:** The `json5` library is significantly slower than the standard standard library `json` module, as it's written in pure Python. However, `json5` is needed to support JSONC features like comments and trailing commas often found in configuration files.
**Action:** Created `src/specify_cli/json_utils.py` that implements a performance fallback mechanism. It attempts `json.loads()` first (which uses the fast C implementation) and falls back to `json5.loads()` only if a `json.JSONDecodeError` occurs. Always import and use this utility instead of `json5.load()` directly.
