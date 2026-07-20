from __future__ import annotations

from typing import List, Union

try:
    import jinja2
except ImportError:
    pass
else:

    class Jinja2TemplatesBase:

        def __init__(self, *directories: str) -> None:
            self.env = self.get_env(self.get_loaders(*directories))

        def get_loaders(self, *directories: str) -> jinja2.BaseLoader:
            pass

        def get_env(self, loader: jinja2.BaseLoader) -> jinja2.Environment:
            pass
