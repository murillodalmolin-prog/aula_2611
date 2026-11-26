from calc1 import subtrair,multi

def test_sub():
    assert subtrair(4, 3) == 1

def test_sub_neg():
    assert subtrair(0, 3) == -3

def test_multi():
    assert multi(4, 3) == 12

def test_multi_neg():
    assert multi(0, -3) == 0
