from numb3rs import main, validate

def test_validate_true():
    assert validate("1.1.1.0") == True
    assert validate("255.255.255.0") == True


def test_validate_false():
    assert validate("275.1.4.0") == False
    assert validate("cat") == False
    assert validate("275.23") == False
    assert validate("1.256.1.1") == False
