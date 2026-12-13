from calculator import add, first_n, multiply


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-2, 5) == -10


def test_first_n():
    assert first_n([1, 2, 3, 4], 2) == [1, 2]
    assert first_n("abcd", 3) == ["a", "b", "c"]
