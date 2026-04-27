import os
import re

def fix_file(filepath):
    with open(filepath, 'r') as f:
        content = f.read()

    # Find the imports that were added at the very top
    match_future = re.search(r'^from __future__ import annotations\n', content, re.MULTILINE)
    match_yaml = re.search(r'^from (\.+)?yaml_utils import yaml_safe_load\n', content, re.MULTILINE)

    # If they are at the top, remove them
    content = re.sub(r'^from __future__ import annotations\n', '', content)
    content = re.sub(r'^from (\.+)?yaml_utils import yaml_safe_load\n', '', content)

    # Put them back after docstring, shebang, and # /// script blocks
    # A robust way is to find the first real code line that isn't a future import
    # But since we know we messed up __init__.py, let's fix it specifically

    lines = content.split('\n')
    insert_idx = 0
    in_docstring = False
    in_script_block = False

    for i, line in enumerate(lines):
        if i == 0 and line.startswith('#!'):
            insert_idx = i + 1
            continue

        if line.startswith('# /// script'):
            in_script_block = True
            continue

        if in_script_block:
            if line.startswith('# ///'):
                in_script_block = False
                insert_idx = i + 1
            continue

        if not in_docstring and line.startswith('"""'):
            in_docstring = True
            if len(line) > 3 and line.endswith('"""'):
                in_docstring = False
                insert_idx = i + 1
            continue

        if in_docstring:
            if line.endswith('"""') or line.startswith('"""'):
                in_docstring = False
                insert_idx = i + 1
            continue

        if not in_script_block and not in_docstring and line.strip() != '' and not line.startswith('#'):
            insert_idx = i
            break

    # Now insert the imports
    imports_to_add = []
    if match_future:
        imports_to_add.append(match_future.group(0).strip())
    if match_yaml:
        imports_to_add.append(match_yaml.group(0).strip())

    if imports_to_add:
        lines = lines[:insert_idx] + imports_to_add + lines[insert_idx:]

    with open(filepath, 'w') as f:
        f.write('\n'.join(lines))

files_to_fix = [
    'src/specify_cli/__init__.py',
    'src/specify_cli/presets.py',
    'src/specify_cli/extensions.py',
    'src/specify_cli/agents.py',
    'src/specify_cli/integrations/catalog.py',
    'src/specify_cli/integrations/base.py',
    'src/specify_cli/workflows/catalog.py',
    'src/specify_cli/workflows/engine.py'
]

for f in files_to_fix:
    fix_file(f)
    print(f"Fixed {f}")
