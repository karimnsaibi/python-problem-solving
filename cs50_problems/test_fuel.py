from fuel import convert, gauge
import pytest

def test_convert():
    assert convert('3/4') == 75
    with pytest.raises(ZeroDivisionError):
        convert('5/0')
    with pytest.raises(ValueError):
        convert('7/5')
    with pytest.raises(ValueError):
        convert('cat/dog')
    with pytest.raises(ValueError):
        convert('cat/5')
    with pytest.raises(ValueError):
        convert('5/dog')

def test_gauge():
    assert gauge(62)=='62%'
    assert gauge(99)=='F'
    assert gauge(1)=='E'
