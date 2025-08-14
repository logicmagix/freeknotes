"""FreekNotes package."""
# Only expose stable utilities at import time to avoid side effects/cycles.
from .utils.get_value import get_value

__all__ = ["get_value"]
