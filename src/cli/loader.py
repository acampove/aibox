'''
Module with code used to load config and provide information
'''
from functools import cache
from aibox_py  import ContainerConf

@cache
def _load_config(env : str) -> ContainerConf:
    return ContainerConf.from_package(package = 'aibox_py_data', loc = f'{env}.yaml')

def add_vars(env : str) -> None:
    '''
    Print environment variable assignments

    Parameters
    -------------
    env: Name of environment
    '''
    cfg = _load_config(env = env)

    for var_name, expr in cfg.variables.items():
        print('--env')
        print(f'{var_name}={expr}')

def add_mounts(env : str) -> None:
    '''
    Print lines with volumes to mount

    Parameters
    -------------
    env: Name of environment
    '''
    cfg = _load_config(env = env)

    for mount in cfg.mounts:
        print('-v')
        print(mount)

def add_network(env : str) -> None:
    '''
    Print network name

    Parameters
    -------------
    env: Name of environment
    '''
    cfg = _load_config(env = env)
    print('--network')
    print(cfg.network)
