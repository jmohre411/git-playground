from hello_world.hello import greet


def test_greet_default():
    assert greet() == "Hello, World!"


def test_greet_name():
    assert greet("Jörg") == "Hello, Jörg!"
