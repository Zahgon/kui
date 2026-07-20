from __future__ import annotations

import abc
import json
from typing import Any, Callable, Dict, Generic, List, Mapping, Type, TypeVar, Union

from baize.exceptions import HTTPException
from pydantic import ValidationError
from typing_extensions import Literal


class RequestValidationError(Exception):
    def __init__(
        self,
        validation_error: ValidationError,
        in_: Literal["path", "query", "header", "cookie", "body"],
    ) -> None:
        self.validation_error = validation_error
        self.in_ = in_

    def errors(self) -> List[Dict[str, Any]]:
        pass

    def json(self, *, indent: Union[None, int] = 2) -> str:
        pass

    @staticmethod
    def schema() -> Dict[str, Any]:
        pass


ErrorHandlerType = TypeVar("ErrorHandlerType", bound=Callable)


class ExceptionMiddlewareBase(Generic[ErrorHandlerType], abc.ABC):
    def __init__(
        self,
        handlers: Mapping[Union[int, Type[BaseException]], ErrorHandlerType] = {},
    ) -> None:
        self._status_handlers: Dict[int, ErrorHandlerType] = {}
        self._exception_handlers: Dict[Type[BaseException], ErrorHandlerType] = {}
        self._init_internal_handlers()
        for key, value in handlers.items():
            self.add_exception_handler(key, value)

    @abc.abstractmethod
    def _init_internal_handlers(self) -> None:
        raise NotImplementedError

    def add_exception_handler(
        self,
        exc_class_or_status_code: Union[int, Type[BaseException]],
        handler: ErrorHandlerType,
    ) -> None:
        pass

    def lookup_handler(self, exc: BaseException) -> ErrorHandlerType | None:
        pass

    def _lookup_exception_handler(
        self, exc_type: Type[BaseException]
    ) -> ErrorHandlerType | None:
        pass
