# Tests for greet function
from src.hello_agent import greet


def test_greet_none():
    assert greet(None) == 'Hello, there'

def test_greet_non_str():
    assert greet(123) == 'Hello, there'


def test_greet_whitespace():
    assert greet('   ') == 'Hello, there'


def test_greet_empty_string():
    assert greet('') == 'Hello, there'


def test_greet_normal_name():
    assert greet('Alice') == 'Hello, Alice'


def test_greet_name_with_whitespace():
    assert greet('  Bob  ') == 'Hello, Bob'