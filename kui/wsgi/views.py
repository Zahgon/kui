from __future__ import annotations

from inspect import isfunction
from typing import TYPE_CHECKING, Any, Callable, List
from typing import cast as typing_cast

from ..routing import SyncViewType
from .requests import request
from .responses import HttpResponse


def required_method(method: str) -> Callable[[SyncViewType], SyncViewType]:
    """
    Set the acceptable request method of the function
    """
    allow_methods = {"HEAD", "GET"} if method == "GET" else {method}
    headers = {"Allow": ", ".join(allow_methods)}

    def decorator(function: SyncViewType) -> SyncViewType:
        pass

    return decorator


class HttpViewMeta(type):
    def __call__(self, *args: Any, **kwds: Any) -> Any:
        instance = super().__call__(*args, **kwds)
        return instance.__impl__()


class HttpView(metaclass=HttpViewMeta):
    HTTP_METHOD_NAMES = [
        "get",
        "post",
        "put",
        "patch",
        "delete",
        "head",
        "options",
        "trace",
    ]

    if TYPE_CHECKING:
        __methods__: List[str]

    def __init_subclass__(cls) -> None:
        cls.__methods__ = [m.upper() for m in cls.HTTP_METHOD_NAMES if hasattr(cls, m)]

    def __impl__(self) -> Any:
        handler = getattr(self, request.method.lower(), self.http_method_not_allowed)
        return handler()

    def http_method_not_allowed(self) -> HttpResponse:
        pass

    @classmethod
    def options(cls) -> HttpResponse:
        pass
