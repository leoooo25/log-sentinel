import argparse
import json
import os
import sys
from datetime import timedelta

from sentinel.alerte import envoyer, message
from sentinel.detection import suspects
from sentinel.lecture import lire_fichier


def main(arguments=None):
    p = argparse.ArgumentParser(prog="log-sentinel")
    p.add_argument("fichier", help="le journal à lire, par exemple /var/log/auth.log")
    p.add_argument("--seuil", type=int, default=5)
    p.add_argument("--minutes", type=int, default=10)
    p.add_argument("--json", action="store_true")
    p.add_argument("--discord", action="store_true")
    args = p.parse_args(arguments)

    evenements = lire_fichier(args.fichier)
    trouves = suspects(evenements, args.seuil, timedelta(minutes=args.minutes))

    if args.json:
        print(json.dumps(trouves, indent=2))
    else:
        print(message(trouves))

    if args.discord and trouves:
        # l'adresse du webhook est un secret, jamais dans le code
        url = os.environ.get("DISCORD_WEBHOOK_URL")
        if not url:
            print("DISCORD_WEBHOOK_URL n'est pas définie", file=sys.stderr)
            return 2
        envoyer(url, message(trouves))

    # code de sortie : 0 = rien, 1 = suspects trouvés, 2 = erreur
    return 1 if trouves else 0


if __name__ == "__main__":
    sys.exit(main())
