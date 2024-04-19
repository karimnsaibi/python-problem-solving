from bank import value

def test_hello():
    assert value('hello')==0

def test_h():
    assert value('How are u')==20

def test_no_h():
    assert value('BONJOUR!')==100
