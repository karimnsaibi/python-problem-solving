from twttr import shorten

def test_lowerCase():
    assert shorten('come along')=='cm alng'

def test_upperCase():
    assert shorten('GO ON!')=='G N!'

def test_numbers():
    assert shorten('2011')=='2011'
