import pytest
from seasons import conversion

def test_valid_date():
    assert conversion("2000-01-01")

    with pytest.raises(SystemExit):
        conversion("February 6th, 1998")

def test_invalid():
    with pytest.raises(SystemExit):
        conversion("2000-13-01")

    with pytest.raises(SystemExit):
        conversion("2000-01-32")
        
    with pytest.raises(SystemExit):
        conversion("abcd-01-01")
