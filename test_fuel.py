from fuel import convert, gauge
import pytest

def test_convert1():
    with pytest.raises(ZeroDivisionError):
        convert('5/0')
def test_convert2():
    with pytest.raises(ValueError):
        convert('7/5')

def test_gauge1():
    assert gauge(62)=='62%'
def test_gauge2():
    assert gauge(99)=='F'
def test_gauge3():
    assert gauge(9)=='E'
