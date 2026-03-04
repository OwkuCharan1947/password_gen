from logic import generate_password

def test_password_length():
    pwd = generate_password(10)
    assert len(pwd) == 10

def test_password_type():
    pwd = generate_password(12)
    assert isinstance(pwd, str)

def test_password_not_empty():
    pwd = generate_password(8)
    assert pwd != ""