import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pytest

from api_client import JsonPlaceholderClient


@pytest.fixture
def api():
    return JsonPlaceholderClient()
