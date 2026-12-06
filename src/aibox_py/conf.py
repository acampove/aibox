from pydantic import BaseModel

class Conf(BaseModel, frozen=True, strict=True, extra='forbid'):
    '''
    Config class meant to represent aibox environments
    '''
    mounts   : list[str]
    variables: dict[str,str]
