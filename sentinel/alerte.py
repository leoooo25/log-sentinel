import json
import urllib.request


# le texte affiché dans le terminal et envoyé sur discord
def message(suspects):
    if not suspects:
        return "Rien à signaler."
    lignes = [f"{len(suspects)} IP suspecte(s) :"]
    # la plus agressive en premier
    for ip, nb in sorted(suspects.items(), key=lambda x: x[1], reverse=True):
        lignes.append(f"- {ip} : {nb} échecs")
    return "\n".join(lignes)


# envoie le message sur un webhook discord (urllib : rien à installer)
def envoyer(url, texte):
    donnees = json.dumps({"content": texte}).encode()
    requete = urllib.request.Request(
        url,
        data=donnees,
        # sans user-agent discord répond 403
        headers={"Content-Type": "application/json", "User-Agent": "log-sentinel"},
    )
    with urllib.request.urlopen(requete, timeout=10) as r:
        return r.status
