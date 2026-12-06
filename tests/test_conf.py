'''
Module with tests for configuration classes
'''
import pytest
import json
import yaml

from pathlib             import Path
from importlib.resources import files
from aibox_py            import ContainerConf

def _load_conf(name : str) -> None:
    trav = files('aibox_py_data').joinpath(name)
    path = Path(str(trav))
    if not path.exists():
        raise ValueError(f'Cannot find: {path}')

    yaml_data = path.read_text(encoding = 'utf-8')
    data      = yaml.safe_load(yaml_data)
    json_data = json.dumps(data)

    ContainerConf.model_validate_json(json_data = json_data)

@pytest.mark.parametrize('name', ['conf_simple.yaml'])
def test_conf(name : str):
    _load_conf(name = name)

