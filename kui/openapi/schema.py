from __future__ import annotations

from typing import TYPE_CHECKING, Optional, Type, Union
from typing import cast as typing_cast

from baize.datastructures import ContentType
from pydantic import BaseModel
from typing_extensions import get_args, get_type_hints

from ..pydantic_compatible import get_model_fields, get_model_json_schema
from ..utils import safe_issubclass

if TYPE_CHECKING:
    from ..asgi import Kui as ASGIKui
    from ..wsgi import Kui as WSGIKui

from . import specification as spec
from .types import UploadFile


def _model_to_schema(model: Type[BaseModel]) -> spec.Schema:
    pass


def schema_request_body(
    body: Type[BaseModel] | None, application: ASGIKui | WSGIKui
) -> Optional[spec.RequestBody]:
    pass


def schema_response(content: Union[Type[BaseModel], spec.Schema]) -> spec.Schema:
    pass
