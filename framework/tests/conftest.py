"""Shared availability contract for optional native integration tests."""
import os
from pathlib import Path

import pytest


@pytest.fixture
def executable():
    configured = os.environ.get('TRAPDOOR_RIBBON_BRIDGE')
    path = Path(configured if configured is not None else 'build/native/ribbon_bridge').resolve()
    if configured is None and not path.exists():
        pytest.skip('native helper unavailable; build framework/native to enable')
    assert path.is_file(), f'configured native helper must exist: {path}'
    return path
