import paisa_ai


def test_version():
    assert paisa_ai.__version__ == "0.1.0"


def test_main_runs(capsys):
    paisa_ai.main()
    assert "Paisa AI" in capsys.readouterr().out
