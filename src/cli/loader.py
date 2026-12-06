'''
Module with code used to load config and provide information
'''
from functools import cache
from aibox_py  import ContainerConf

@cache
def _load_config(env : str) -> ContainerConf:
    return ContainerConf.from_package(package = 'aibox_py_data', loc = f'{env}.yaml')

def print_vars(env : str) -> None:
    cfg = _load_config(env = env)

    for var_name, expr in cfg.variables.items():
        print(f'--env {var_name}={expr}')
