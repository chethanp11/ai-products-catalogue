import pytest
from main_Statistics import calculate_statistics

def test_calculate_statistics():
    assert calculate_statistics([1, 2, 3]) == {"Mean": 2.0, "Median": 2.0}
    assert calculate_statistics([]) is None
    assert calculate_statistics([1, 2, "a"]) is None

def test_main():
    from main_Statistics import *

def test_app():
    from app_Statistics import *