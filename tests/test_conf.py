'''
Module with tests for configuration classes
'''
import pytest

from aibox_py import ContainerConf

@pytest.mark.parametrize('name', ['test_simple.yaml'])
def test_conf(name : str):
    ContainerConf.from_package(package = 'aibox_py_data', loc = name)

