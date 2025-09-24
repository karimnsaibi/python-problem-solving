import pytest
from um import count

def test_single_occurrence():
    assert count("hello, um, world") == 1

def test_multiple_occurrences():
    assert count("um, hello, um, world") == 2


def test_substring_occurrence():
    assert count("yum") == 0
    assert count("yummy") == 0

def test_case_insensitivity():
    assert count("UM") == 1
    assert count("uM") == 1
    assert count("Um") == 1

def test_special_characters():
    assert count("um...") == 1
    assert count("...um") == 1
    assert count("um! um? um,") == 3

def test_empty_string():
    assert count("") == 0
