import os
import re

def process_file(filepath):
    with open(filepath, 'r') as f:
        content = f.read()

    # If the file already uses yaml_safe_load, skip
    if "from specify_cli.yaml_utils import" in content:
        return

    # Check if we need to replace yaml.safe_load
    if "yaml.safe_load" in content or "yaml.dump(" in content:
        # First, add the import
        import_stmt = "from specify_cli.yaml_utils import yaml_safe_load, yaml_dump"

        # Try to find a good place for the import
        if "import yaml" in content:
            content = content.replace("import yaml", f"import yaml\n{import_stmt}")
        else:
            # Just add it near the top
            lines = content.split('\n')
            for i, line in enumerate(lines):
                if not line.startswith('#') and not line.startswith('"""') and line.strip() != "":
                    lines.insert(i, import_stmt)
                    break
            content = '\n'.join(lines)

        # Replace yaml.safe_load
        content = content.replace("yaml.safe_load(", "yaml_safe_load(")
        # Replace _yaml.safe_load (in extensions.py)
        content = content.replace("_yaml.safe_load(", "yaml_safe_load(")

        # Replace yaml.dump
        content = re.sub(r'yaml\.dump\((.*?)(?:,\s*default_flow_style=[^,)]*)?(?:,\s*sort_keys=[^,)]*)?(?:,\s*allow_unicode=[^,)]*)?\)',
                         r'yaml_dump(\1)', content)
        content = content.replace("_yaml.dump(", "yaml_dump(")

        with open(filepath, 'w') as f:
            f.write(content)
        print(f"Updated {filepath}")

for root, _, files in os.walk('src/'):
    for file in files:
        if file.endswith('.py') and file != 'yaml_utils.py':
            process_file(os.path.join(root, file))

# Wait, let's just make the changes more cleanly using sed or manual edits for specific files
