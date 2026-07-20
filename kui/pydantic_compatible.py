import copy
from typing import Any, Dict, Tuple, Type

from pydantic import BaseModel
from pydantic import __version__ as pydantic_version

IS_V1 = pydantic_version.startswith("1.")

REF_TEMPLATE = "#/components/schemas/{model}"

__all__ = [
    "IS_V1",
    "validate_model",
    "get_model_fields",
    "get_model_json_schema",
    "create_root_model",
    "Undefined",
    "to_jsonable_python",
]

if IS_V1:
    from pydantic import create_model
    from pydantic.fields import ModelField, Undefined  # type: ignore
    from pydantic.json import pydantic_encoder as to_jsonable_python

    DEFINITIONS_KEY = "definitions"

    def validate_model(model: Type[BaseModel], v: Any) -> Tuple[Type[BaseModel], Any]:
        pass

    def get_model_fields(model: Type[BaseModel]) -> Dict[str, ModelField]:  # type: ignore
        pass

    def get_model_json_schema(model: Type[BaseModel]) -> Dict[str, str]:
        pass

    def create_root_model(type_: Any) -> Type[BaseModel]:
        pass
else:
    from pydantic import RootModel
    from pydantic.fields import FieldInfo
    from pydantic_core import PydanticUndefined as Undefined
    from pydantic_core import to_jsonable_python

    DEFINITIONS_KEY = "$defs"

    def validate_model(model: Type[BaseModel], v: Any) -> Tuple[Type[BaseModel], Any]:
        pass

    def get_model_fields(model: Type[BaseModel]) -> Dict[str, FieldInfo]:  # type: ignore
        pass

    def get_model_json_schema(model: Type[BaseModel]) -> Dict[str, str]:
        pass

    def create_root_model(type_: Any) -> Type[BaseModel]:
        pass
