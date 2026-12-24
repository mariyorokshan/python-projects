from fuel import gauge
from fuel import convert
import pytest

def test_convert():
    assert convert("3/4") == 75
    assert convert("1/2") == 50
    assert convert("1/4") == 25

    with pytest.raises(ValueError):
        convert("Cat/12")

    with pytest.raises(ValueError):
        convert("6/dog")

    with pytest.raises(ValueError):
        convert("13/12")

    with pytest.raises(ZeroDivisionError):
        convert("5/0")

def test_gauge():
    assert gauge(0.5) == "E"
    assert gauge(99.5) == "F"
    assert gauge(56) == "56%"


