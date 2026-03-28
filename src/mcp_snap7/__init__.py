__version__ = "0.1.0"
__all__ = ["mcp", "client"]

from typing import TYPE_CHECKING

from ._mcp import mcp

if TYPE_CHECKING:
    from ._client import Snap7Client
