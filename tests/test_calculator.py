import pytest
from string_calculator.calculator import add

def test_empty_string_returns_zero():
    assert add("") == 0

def test_single_number():
    assert add("5") == 5

def test_two_numbers():
    assert add("1,2") == 3
    
def test_any_amount_of_numbers():
    assert add("1,2,3,4") == 10

def test_newline_as_delimiter():
    assert add("1\n2,3") == 6

def test_custom_delimiter():
    assert add("//;\n1;2") == 3

def test_negative_numbers_raise():
    with pytest.raises(ValueError) as exc:
        add("1,-2,3,-4")
    assert "negative numbers not allowed -2,-4" in str(exc.value)

def test_rejects_consecutive_delimiters():
    with pytest.raises(ValueError) as exc:
        add("1,,2")
    assert "invalid empty number" in str(exc.value)

def test_rejects_trailing_delimiter():
    with pytest.raises(ValueError) as exc:
        add("1,2,")
    assert "invalid empty number" in str(exc.value)