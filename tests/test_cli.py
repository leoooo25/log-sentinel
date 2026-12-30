from sentinel.__main__ import main


def test_fichier_exemple(capsys):
    code = main(["exemples/auth.log"])
    sortie = capsys.readouterr().out
    assert code == 1
    assert "203.0.113.7" in sortie
    assert "198.51.100.4" not in sortie
