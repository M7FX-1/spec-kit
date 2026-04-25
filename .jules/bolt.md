## 2025-04-25 - Use CSafeLoader for pyyaml performance
**Learning:** `pyyaml` uses a pure-Python parser (`SafeLoader`) by default which is very slow compared to the C-based `CSafeLoader`. Parsing many `.yml` configuration files with `yaml.safe_load(...)` can be a significant bottleneck in spec-kit.
**Action:** Use the custom `yaml_safe_load` utility from `specify_cli.yaml_utils` which falls back to `SafeLoader` if `libyaml` is unavailable.
