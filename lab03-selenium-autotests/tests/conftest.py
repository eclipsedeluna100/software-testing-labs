import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pytest

from driver_factory import create_driver


@pytest.fixture
def driver():
    drv = create_driver()
    yield drv
    drv.quit()
