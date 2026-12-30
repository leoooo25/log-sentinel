# log-sentinel

![CI](https://github.com/leoooo25/log-sentinel/actions/workflows/ci.yml/badge.svg)

Un petit outil en Python qui lit les journaux SSH d'un serveur, repère les IP qui essaient de deviner un mot de passe, et peut prévenir sur Discord.

```
 /var/log/auth.log ──> lecture (regex) ──> détection (seuil + fenêtre de temps) ──> terminal ou Discord
```

## Exemple

```
$ python3 -m sentinel exemples/auth.log
1 IP suspecte(s) :
- 203.0.113.7 : 6 échecs
```

Dans `exemples/auth.log`, `203.0.113.7` essaie 6 fois en 2 minutes : c'est un robot. `198.51.100.4` essaie 5 fois en 2 heures : trop lent pour être sûr, il n'est pas signalé (sauf avec `--minutes 180`).

## Lancer

Avec Python (rien à installer, tout est dans la bibliothèque standard) :
```bash
python3 -m sentinel exemples/auth.log
python3 -m sentinel exemples/auth.log --seuil 3 --minutes 60
python3 -m sentinel exemples/auth.log --json
```

Avec Docker :
```bash
docker build -t log-sentinel .
docker run --rm -v "$PWD/exemples:/logs:ro" log-sentinel /logs/auth.log

# le vrai journal : il faut le groupe adm pour le lire
docker run --rm -v /var/log/auth.log:/auth.log:ro --group-add "$(getent group adm | cut -d: -f3)" log-sentinel /auth.log
```

L'alerte Discord : l'adresse du webhook est lue dans une variable d'environnement, jamais dans le code.
```bash
read -s DISCORD_WEBHOOK_URL && export DISCORD_WEBHOOK_URL
python3 -m sentinel /var/log/auth.log --discord
```

Le code de sortie : `0` rien trouvé, `1` des IP suspectes, `2` erreur. Un script peut donc réagir : `python3 -m sentinel auth.log || echo alerte`.

## Comment ça marche

| Fichier | Rôle |
|---|---|
| `sentinel/lecture.py` | une regex garde seulement les lignes `Failed password` et en sort la date, l'utilisateur et l'IP |
| `sentinel/detection.py` | les dates sont rangées par IP puis triées ; une **fenêtre glissante** (deux index qui avancent) compte les échecs en moins de 10 minutes |
| `sentinel/alerte.py` | le message, et l'envoi sur le webhook Discord avec `urllib` |
| `sentinel/__main__.py` | les options de la ligne de commande (`argparse`) |

Pourquoi une fenêtre de temps et pas un simple total : 5 erreurs en un mois, c'est quelqu'un qui oublie son mot de passe. 5 erreurs en une minute, c'est une attaque.

## Tests

```bash
pip install pytest ruff
python3 -m pytest -q     # 7 tests
ruff check .
```
La CI lance ruff, les tests et la construction de l'image à chaque push.

## Les limites

- Il ne lit que les échecs de mot de passe (pas les clés refusées, pas les autres services).
- Il ne bloque pas l'IP : c'est le travail de fail2ban ou d'ufw.
- Il relit tout le fichier à chaque lancement.

## Ce que j'ajouterais

- Bloquer l'IP avec ufw.
- Lire directement `journalctl`.
- Le lancer toutes les 5 minutes avec un timer systemd.
