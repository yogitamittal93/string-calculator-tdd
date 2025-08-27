import pytest
from string_calculator.calculator import add, ParseError, MAX_INPUT_LEN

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

def test_bracketed_multi_char_delimiter():
    assert add("//[***]\n1***2***3") == 6

def test_multiple_bracketed_delimiters():
    assert add("//[*][%]\n1*2%3") == 6

def test_header_without_newline_raises():
    with pytest.raises(ValueError, match="custom delimiter header must be followed by newline"):
        add("//;123")  # no \n after header

def test_empty_bracketed_delimiter_raises():
    with pytest.raises(ValueError, match="invalid bracketed delimiter header"):
        add("//[]\n1")

def test_invalid_single_delimiter_length_raises():
    with pytest.raises(ValueError, match=r"single custom delimiter must be one character or use \[delim\] form"):
        add("//ab\n1ab2")

def test_negative_numbers_raise_all():
    with pytest.raises(ValueError, match="negative numbers not allowed -3,-5"):
        add("1,-3,2,-5")

def test_empty_bracketed_delimiter_raises():
    with pytest.raises(ValueError, match="invalid bracketed delimiter header"):
        add("//[]\n1")

# 2. Non-integer tokens
def test_non_integer_token_raises():
    with pytest.raises(ParseError, match="invalid number 'a'"):
        add("1,a,3")

# 3. Consecutive delimiters (already partially covered)
def test_consecutive_delimiters_raises():
    with pytest.raises(ValueError, match="invalid empty number"):
        add("1,,2")

# 4. Trailing delimiter
def test_trailing_delimiter_raises():
    with pytest.raises(ValueError, match="invalid empty number"):
        add("1,2,")

def test_input_must_be_string():
    with pytest.raises(ValueError, match="input must be a string"):
        add(None)
    with pytest.raises(ValueError, match="input must be a string"):
        add(123)

# 2. Input too large
def test_input_too_large():
    long_input = "1" * (MAX_INPUT_LEN + 1)
    with pytest.raises(ParseError, match="input too large"):
        add(long_input)

def test_ignore_numbers_greater_than_1000():
    assert add("2,1001") == 2
    assert add("1000,2") == 1002
    assert add("1001,1002,3") == 3
