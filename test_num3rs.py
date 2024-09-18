from numb3rs import validate

def test_valid_ips():
    assert validate("1.2.3.4") == True
    assert validate("127.0.0.1") == True
    assert validate("255.255.255.255") == True
    assert validate("192.168.0.1") == True

def test_invalid_ips():
    assert validate("275.3.6.28") == False  # Out of range
    assert validate("256.256.256.256") == False  # Out of range
    assert validate("192.168.1") == False  # Incomplete address
    assert validate("1234.5.6.7") == False  # Invalid octet
    assert validate("1.2.3.256") == False  # Out of range

def test_non_numeric_ips():
    assert validate("abc.def.ghi.jkl") == False  # Letters
    assert validate("123.456.78.90abc") == False  # Letters at the end
    assert validate("1.2.3.-1") == False  # Negative numbers
