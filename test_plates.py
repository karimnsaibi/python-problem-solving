from plates import is_valid

def test_len():
    assert is_valid('a')==False
    assert is_valid('aaaaaaaaaaaaaaaaaaaa')==False

def test_alpha():
    assert is_valid('fgd52')==True
    assert is_valid('52dfg')==False
    assert is_valid('v2dfg')==False
    assert is_valid('2vdfg')==False

def test_numbers():
    assert is_valid('ab523c')==False
    assert is_valid('ab3c5')==False

def test_alnum():
    assert is_valid('ab53')==True
    assert is_valid('ab,53')==False

def test_zero():
    assert is_valid('CS50')==True
    assert is_valid('CS05')==False
