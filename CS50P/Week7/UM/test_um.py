from um import count

def test_words_with_um_in_them():
    assert count("yummy") == 0
    assert count("yum") == 0

def test_numbers():
    assert count("123") == 0
    assert count("2929") == 0

def test_count():
    assert count("    uM          ") == 1
    assert count("UM") == 1
    assert count("Um um um") == 3
    assert count("um whats up um") == 2
    assert count("oh um yeah this is my mum") == 1
