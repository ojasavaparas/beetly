import bitly


def test_main_runs(capsys):
    bitly.main()
    out = capsys.readouterr().out
    assert "bitly" in out.lower()
