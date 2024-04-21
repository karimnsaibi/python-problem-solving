from fuel import convert, gauge
import pytest

def test_convert():
    with pytest.raises(ValueError):
        convert('7/5')
    with pytest.raises(ZeroDivisionError):
        convert('5/0')

def test_gauge():
    with pytest.raises(ValueError):
        gauge('5/8')
    assert gauge(0.62)=='62%'
    assert gauge(0.99)=='E'
    assert gauge(0.1)=='F'
