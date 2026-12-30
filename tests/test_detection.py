from datetime import datetime, timedelta

from sentinel.detection import suspects


def ev(ip, minute):
    return {"ip": ip, "user": "root", "quand": datetime(2026, 12, 29, 10, minute)}


def test_au_dessus_du_seuil():
    evenements = [ev("1.1.1.1", m) for m in range(5)]
    assert suspects(evenements, seuil=5) == {"1.1.1.1": 5}


def test_en_dessous_du_seuil():
    evenements = [ev("1.1.1.1", m) for m in range(4)]
    assert suspects(evenements, seuil=5) == {}


def test_trop_etale_dans_le_temps():
    evenements = [ev("1.1.1.1", m) for m in (0, 15, 30, 45, 59)]
    assert suspects(evenements, seuil=5, fenetre=timedelta(minutes=10)) == {}
