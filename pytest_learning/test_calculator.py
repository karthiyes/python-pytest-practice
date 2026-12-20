from calculator import add,sub

def test_add():
    result = add(10, 20)

    assert result == 30
def test_sub():
    result = sub (20 , 10)
    assert result == 10   