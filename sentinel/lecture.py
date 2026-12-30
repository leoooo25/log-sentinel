import re
from datetime import datetime

# exemple de ligne qu'on cherche :
# 2026-12-29T10:15:02.123456+01:00 serveur sshd[812]: Failed password for root from 203.0.113.7 port 52144 ssh2
# sshd-session : le nom du processus sur les ubuntu récents
MOTIF = re.compile(
    r"^(\S+) \S+ sshd(?:-session)?\[\d+\]: "
    r"Failed password for (?:invalid user )?(\S+) from (\d+\.\d+\.\d+\.\d+) port"
)


# renvoie la date, le user et l'ip, ou None si c'est pas un échec ssh
def lire_ligne(ligne):
    m = MOTIF.search(ligne)
    if m is None:
        return None
    return {
        "quand": datetime.fromisoformat(m.group(1)),
        "user": m.group(2),
        "ip": m.group(3),
    }


def lire_fichier(chemin):
    evenements = []
    # errors="replace" : pour pas planter sur des caractères bizarres envoyés par un attaquant
    with open(chemin, encoding="utf-8", errors="replace") as f:
        for ligne in f:
            e = lire_ligne(ligne)
            if e is not None:
                evenements.append(e)
    return evenements
