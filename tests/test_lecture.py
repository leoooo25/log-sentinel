from sentinel.lecture import lire_ligne


def test_echec_root():
    e = lire_ligne("2026-12-29T10:01:00.000000+01:00 serveur sshd[810]: Failed password for root from 203.0.113.7 port 52144 ssh2")
    assert e["ip"] == "203.0.113.7"
    assert e["user"] == "root"


def test_utilisateur_inconnu():
    e = lire_ligne("2026-12-29T10:01:40.000000+01:00 serveur sshd[812]: Failed password for invalid user admin from 203.0.113.7 port 52160 ssh2")
    assert e["user"] == "admin"


def test_ligne_ignoree():
    assert lire_ligne("2026-12-29T10:00:01.000000+01:00 serveur sshd[801]: Accepted publickey for leo from 192.168.1.20 port 50122 ssh2") is None
