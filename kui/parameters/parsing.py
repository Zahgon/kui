from __future__ import annotations

import inspect
from itertools import groupby
from typing import Any, Dict, Tuple, Type, Union
from typing import cast as typing_cast

from pydantic import BaseModel, create_model
from pydantic.fields import FieldInfo
from typing_extensions import Annotated, Literal, get_args, get_origin

from ..pydantic_compatible import create_root_model
from ..utils import safe_issubclass
from .fields import (
    BaseHTTPFieldInfo,
    Depends,
    InBody,
    InCookie,
    InHeader,
    InPath,
    InQuery,
)


def get_annotated_args(tp):
    pass


def sorted_groupby(iterable, key):
    pass


def _parse_parameters_and_request_body_to_model(
    sig: inspect.Signature,
) -> Tuple[
    Dict[Literal["path", "query", "header", "cookie"], Type[BaseModel]] | None,
    Type[BaseModel] | None,
    Dict[Type[BaseModel], str],
    Dict[Literal["path", "query", "header", "cookie"], Dict[str, Any]],
]:
    pass


def _parse_depends_attrs(sig: inspect.Signature) -> Dict[str, Depends]:
    pass


def _create_new_signature(sig: inspect.Signature) -> inspect.Signature:
    pass
