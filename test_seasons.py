import pytest
from seasons import check, calculate_days_in_minutes
from datetime import datetime
import inflect

def test_check_valid_date():
    assert check("2000-01-01") == datetime(2000, 1, 1)

def test_check_invalid_date():
    with pytest.raises(SystemExit):
        check("invalid-date")

def test_calculate_days_in_minutes():
    bd = datetime(2000, 1, 1)

    today = datetime.today()

    expected_minutes = (today - bd).days * 24 * 60

    inflect_engine = inflect.engine()
    expected_result = inflect_engine.number_to_words(expected_minutes, andword="")

    assert calculate_days_in_minutes(bd) == expected_result
