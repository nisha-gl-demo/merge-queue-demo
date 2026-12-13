from app import add

def test_add_negative():
    assert add(-1, -1) == -2
