import json
from pathlib import Path

import pytest

from eodh_workflow.testing import stage_item

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def input_item() -> dict:
    """
    The Sentinel-2 item the helper tests are written against. It overrides the workflow's own
    `input_item` from tests/conftest.py, so the helper tests pass whatever item the workflow uses.
    """
    return json.loads((FIXTURES / "sentinel2_item.json").read_text())


@pytest.fixture
def staged(tmp_path, input_item) -> Path:
    """A stage-in directory for the helpers' own item."""
    return stage_item(input_item, tmp_path / "staged")
