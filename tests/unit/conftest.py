"""Mark everything under tests/unit as ``unit`` so a file can never be skipped by ``-m unit``."""

from pathlib import Path

import pytest

_UNIT_DIR = Path(__file__).parent


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    for item in items:
        if _UNIT_DIR in Path(str(item.fspath)).parents:
            item.add_marker(pytest.mark.unit)
