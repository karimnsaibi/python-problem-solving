from plates import is_valid

def test_len():
    assert is_valid('a')==False
    assert is_valid('aaaaaaaaaaaaaaaaaaaa')==False

def test_2alpha():
    assert is_valid('52dfg')==False

def test_alpha():
    assert is_valid('ab523')==False

def test_alnum():
    assert is_valid('ab53c!')==False

def test_zero():
    assert is_valid('ab03cs')==False
