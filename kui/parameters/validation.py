from __future__ import annotations

from typing import (
    TYPE_CHECKING,
    Any,
    Dict,
    Generator,
    List,
    Sequence,
    Tuple,
    Type,
    Union,
)

from baize.datastructures import FormData
from pydantic import BaseModel, ValidationError
from typing_extensions import Literal

from ..exceptions import RequestValidationError
from ..pydantic_compatible import validate_model
from .parsing import sorted_groupby

if TYPE_CHECKING:
    from ..asgi.requests import HTTPConnection as ASGIConnection
    from ..wsgi.requests import HTTPConnection as WSGIConnection


def _merge_multi_value(
    items: Sequence[Tuple[str, Any]],
) -> Dict[str, Union[Any, List[Any]]]:
    pass


def _validate_parameters_and_request_body(
    parameters: Dict[Literal["path", "query", "header", "cookie"], Type[BaseModel]],
    request_body: Type[BaseModel] | None,
    request: ASGIConnection | WSGIConnection,
) -> Generator[None, Any, List[Tuple[Type[BaseModel], Any]]]:
    pass


def _convert_model_data_to_keyword_arguments(
    data: List[Tuple[Type[BaseModel], Any]],
    exclusive_models: Dict[Type[BaseModel], str],
) -> Dict[str, Any]:
    pass
