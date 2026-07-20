from __future__ import annotations

import asyncio
import json
from hashlib import md5

from ..openapi import OpenAPI as _OpenAPI
from .requests import request
from .responses import HTMLResponse, JSONResponse
from .routing import HttpRoute, Routes


class OpenAPI(_OpenAPI):
    @property
    def routes(self) -> Routes:
        pass
