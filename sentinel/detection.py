from collections import defaultdict
from datetime import timedelta


# une ip est suspecte si elle fait au moins `seuil` échecs en moins de `fenetre`
def suspects(evenements, seuil=5, fenetre=timedelta(minutes=10)):
    # on range les dates par ip
    par_ip = defaultdict(list)
    for e in evenements:
        par_ip[e["ip"]].append(e["quand"])

    resultat = {}
    for ip, dates in par_ip.items():
        dates.sort()
        # fenêtre glissante : debut et fin avancent sur la liste triée
        debut = 0
        for fin in range(len(dates)):
            # on avance le début tant que la fenêtre est trop large
            while dates[fin] - dates[debut] > fenetre:
                debut += 1
            if fin - debut + 1 >= seuil:
                resultat[ip] = len(dates)
                break
    return resultat
