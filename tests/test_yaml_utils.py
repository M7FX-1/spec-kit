from specify_cli.yaml_utils import yaml_safe_load, yaml_safe_dump, yaml_dump

def test_yaml_safe_load():
    data = "key: value\nlist:\n  - 1\n  - 2\n"
    loaded = yaml_safe_load(data)
    assert loaded == {"key": "value", "list": [1, 2]}

def test_yaml_safe_dump():
    data = {"key": "value", "list": [1, 2]}
    dumped = yaml_safe_dump(data, sort_keys=False)
    assert dumped == "key: value\nlist:\n- 1\n- 2\n"

def test_yaml_dump():
    data = {"key": "value", "list": [1, 2]}
    dumped = yaml_dump(data, sort_keys=False)
    assert dumped == "key: value\nlist:\n- 1\n- 2\n"
