'''
Module holding configuration classes for AIBOX
'''
import os
import yaml
import json

from importlib.resources import files
from pydantic            import BaseModel, field_validator
from enum                import StrEnum, auto
from pathlib             import Path
from typing              import TypeVar, Protocol, Self

# --------------------------------
class SerializableProtocol(Protocol):
    def model_dump_json(self, *, indent: int) -> str: ...
    @classmethod
    def model_validate_json(cls, *, json_data : str) -> Self: ...
# --------------------------------
TSerializable = TypeVar('TSerializable', bound=SerializableProtocol)
class Serializable:
    '''
    Implements:

    to_json     : Dump object to JSON
    from_json   : Load config from path to JSON file
    from_package: Load a config from data package, not absolute path
    '''
     # ---------------------------------
    @classmethod
    def from_package(cls : type[TSerializable], package : str, loc : str) -> TSerializable:
        '''
        Parameters
        --------------
        log: String defining location of config WRT systematics_data

        Returns
        --------------
        Config object
        '''
        cpath = files(package).joinpath(loc)
        cpath = Path(str(cpath))

        return cls.from_yaml(path = cpath)
    # ---------------------------
    @classmethod
    def from_yaml(cls : type[TSerializable], path : Path) -> TSerializable:
        yaml_string= path.read_text()
        data       = yaml.safe_load(yaml_string)
        string     = json.dumps(data)

        return cls.model_validate_json(json_data = string)
    # ---------------------------
    @classmethod
    def from_json(cls : type[TSerializable], path : Path) -> TSerializable:
        '''
        Parameters
        ----------------
        path: Path to JSON file holding object data

        Returns
        ----------------
        Instance of serializable object
        '''
        string = path.read_text()

        return cls.model_validate_json(json_data = string)
    # ---------------------------
    def to_json(self : SerializableProtocol, path : Path) -> None:
        '''
        Parameters
        ---------------
        path: Path to JSON file where current object will be serialized
        '''
        path.parent.mkdir(parents = True, exist_ok = True)

        string = self.model_dump_json(indent = 2)
        path.write_text(string)
# --------------------------------
class Network(StrEnum):
    host = auto()
# --------------------------------
class ContainerConf(BaseModel, Serializable, frozen=True, strict=True, extra='forbid'):
    '''
    Config class meant to represent aibox environments
    '''
    mounts   : list[str]
    variables: dict[str,str]
    network  : Network
    # --------------------------------
    @field_validator('variables')
    @classmethod
    def validate_variables(cls, value : dict[str,str]) -> dict[str,str]:
        unpacked = dict()
        for key, val in value.items():
            if not val.startswith('$'):
                unpacked[key] = val
                continue

            val_strp = val.lstrip('$')
            variable = os.environ[val_strp]

            unpacked[key] = variable

        return unpacked
# --------------------------------
