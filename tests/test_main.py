from hello_app.__main__ import main


def test_MainPrintsHello(capsys):
    assert main([]) == 0
    assert "Hello, World!" in capsys.readouterr().out


def test_MainReturnsZero():
    assert main(["Nazar"]) == 0
