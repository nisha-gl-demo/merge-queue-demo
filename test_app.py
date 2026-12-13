from app import sum_numbers, greet

def test_add():
    assert sum_numbers(2, 3) == 5

def test_greet():
    assert greet("GitLab") == "Hello, GitLab!"
