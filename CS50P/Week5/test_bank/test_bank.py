from bank import value

def test_value_hello():
    assert value("hello you") == 0
    assert value("Hello 123") == 0
    assert value("hello, this is CS50P") == 0

def test_value_h():
    assert value("Hi you") == 20
    assert value("hey, this is CS50P") == 20
    assert value("hola, this is CS50P!") == 20

def test_value():
    assert value("Yoooo whats up") == 100
    assert value("ood morning, this is CS50P") == 100
    assert value("whats up? this is CS50P!") == 100
