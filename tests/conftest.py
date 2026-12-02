import json
from datetime import UTC, datetime
from pathlib import Path

import pytest

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def league_payload() -> dict:
    return json.loads((FIXTURES / "league_challenger.json").read_text(encoding="utf-8"))


@pytest.fixture
def extracted_at() -> datetime:
    return datetime(2026, 1, 15, 12, 0, 0, tzinfo=UTC)
