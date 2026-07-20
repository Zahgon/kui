from __future__ import annotations

import argparse
import inspect
import os
import sys
import typing

from ..utils import import_from_string
from ..utils.inspect import get_object_filepath, get_raw_handler
from .extensions.multimethod import is_multimethod_view


def display_urls() -> None:
    pass
