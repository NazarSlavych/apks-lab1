from hello_app.core import add, greet


def test_BasicAddition():
    assert add(2, 3) == 5


def test_AdditionWithNegative():
    assert add(-2, 3) == 1


def test_GreetDefault():
    assert greet() == "Hello, World!"


def test_GreetName():
    assert greet("Nazar") == "Hello, Nazar!"
