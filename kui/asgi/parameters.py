from __future__ import annotations

import functools
import inspect
from contextlib import AsyncExitStack, asynccontextmanager, contextmanager
from typing import Any, Callable, Dict, List, Tuple, Type, TypeVar
from typing import cast as typing_cast

from baize.datastructures import FormData
from pydantic import BaseModel

from ..parameters import (
    _convert_model_data_to_keyword_arguments,
    _create_new_signature,
    _merge_multi_value,
    _parse_depends_attrs,
    _parse_parameters_and_request_body_to_model,
    _update_docs,
    _validate_parameters_and_request_body,
    create_auto_params,
)
from ..parameters.fields import Depends
from ..utils import is_async_gen_callable, is_coroutine_callable, is_gen_callable
from .requests import http_connection, request

CallableObject = TypeVar("CallableObject", bound=Callable)


__all__ = [
    "auto_params",
]


async def call_dependencies_injection(
    depend_functions: Dict[str, Callable[..., Any]],
    depend_attrs: Dict[str, Depends],
    cache: Dict[Any, Any],
    close_soon: AsyncExitStack,
    after_response: AsyncExitStack,
) -> Dict[str, Any]:
    pass


def _create_new_callback(callback: CallableObject) -> CallableObject:
    pass


auto_params = create_auto_params(_create_new_callback)
