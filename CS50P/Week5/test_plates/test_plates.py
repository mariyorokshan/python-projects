from plates import is_valid

def test_isalnum():
    assert is_valid("$#@cs") == False
    assert is_valid("Cs67%") == False
    assert is_valid("_-fae") == False

def test_isalpha():
    assert is_valid("23Csfd") == False
    assert is_valid("1Cgsfo") == False
    assert is_valid("C4djsk") ==  False

def test_len():
    assert is_valid("s") == False
    assert is_valid("7") == False
    assert is_valid("sherlock") == False
    assert is_valid("CS503526") == False

def test_startswith():
    assert is_valid("1Csgd") == False
    assert is_valid("Csy08s") == False
    assert is_valid("Hsk00") == False

def test_valid():
    assert is_valid("CS50") == True
    assert is_valid("HELLO") == True
    assert is_valid("AB123") == True
    assert is_valid("AAA222") == True
    assert is_valid("AAA22A") == False
    assert is_valid("12ABC") == False
    assert is_valid("12") == False
    assert is_valid("1234") == False


