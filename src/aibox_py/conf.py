'''
Module holding configuration classes for AIBOX
'''

from pydantic import BaseModel
from enum     import StrEnum, auto

class Network(StrEnum):
    host = auto()

class ContainerConf(BaseModel, frozen=True, strict=True, extra='forbid'):
    '''
    Config class meant to represent aibox environments
    '''
    mounts   : list[str]
    variables: dict[str,str]
    network  : Network
