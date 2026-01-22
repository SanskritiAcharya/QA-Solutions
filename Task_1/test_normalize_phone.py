import pytest
from phone_utils import normalize_phone

#Valid Test Cases
def test_valid_with_country_code():
    assert normalize_phone("+9779812345678") == "+9779812345678"
def test_valid_starting_with_zero():
    assert normalize_phone("09812345678") == "+9779812345678"
def test_valid_10_digit_number():
    assert normalize_phone("9812345678") == "+9779812345678"

#Invalid Test Cases
def test_invalid_short_number():
    with pytest.raises(ValueError):
        normalize_phone("981234567")
def test_invalid_wrong_start():
    with pytest.raises(ValueError):
        normalize_phone("9612345678")
def test_invalid_random_string():
    with pytest.raises(ValueError):
        normalize_phone("abcdefghij")

#Edge Cases
def test_empty_string():
    with pytest.raises(ValueError):
        normalize_phone("")

def test_spaces_and_dashes_handling():
    assert normalize_phone("98-1234-5678") == "+9779812345678"

