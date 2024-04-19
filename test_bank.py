from bank import value

def test_hello():
    assert value('hello')==0

def test_h():
    assert value('how are u')==20

def test_no_h():
    assert value('bonjour')==100
