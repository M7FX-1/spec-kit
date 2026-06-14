## 2024-06-14 - Optimize JSON5 parsing fallback
**Learning:** The `json5` library in Python is significantly slower than the standard `json` module, which is implemented in C. When dealing with JSON files that *might* contain comments (JSONC features), eagerly parsing them with `json5.load()` introduces a severe performance bottleneck.
**Action:** Always attempt to parse potentially-JSONC files using the fast standard `json.load()` first. Only fall back to `json5.load()` (after resetting the file pointer with `f.seek(0)`) if a `json.JSONDecodeError` occurs.
