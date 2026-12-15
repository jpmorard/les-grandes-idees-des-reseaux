"""Budget théorique d'un cache KV dense, avec des requêtes de même longueur.
Hors métadonnées et mémoire temporaire. Le partage suppose un préfixe
strictement compatible et autorisé. Aucun débit matériel n'est prédit.
"""

import argparse
import inspect

MIO = 2**20


def budget(
    longueur=8192,
    prefixe=4096,
    requetes=4,
    bloc=16,
    budget_mio=3072,
    reserve_mio=0,
    partager=False,
    couches=32,
    tetes_kv=8,
    largeur=128,
    octets=2,
):
    if (
        min(longueur, requetes, bloc, budget_mio, couches, tetes_kv, largeur, octets)
        < 1
    ):
        raise ValueError(
            "Les dimensions et le budget doivent être strictement positifs."
        )
    if not 0 <= prefixe <= longueur or not 0 <= reserve_mio <= budget_mio:
        raise ValueError("Vérifiez la longueur du préfixe et la réserve de mémoire.")
    unite = 2 * couches * tetes_kv * largeur * octets
    par_lecteur = (longueur + bloc - 1) // bloc
    communs = prefixe // bloc if partager else 0
    blocs = par_lecteur * requetes - communs * (requetes - 1)
    alloue = blocs * bloc * unite
    libre = (budget_mio - reserve_mio) * MIO - alloue
    croissance = (
        None
        if libre < 0
        else par_lecteur * bloc - longueur + libre // (bloc * unite * requetes) * bloc
    )
    return dict(
        utile=longueur * requetes * unite,
        blocs=blocs,
        alloue=alloue,
        libre=libre,
        croissance=croissance,
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for nom, param in inspect.signature(budget).parameters.items():
        valeur = param.default
        option = "--" + nom.replace("_", "-")
        if nom == "partager":
            p.add_argument(
                option,
                action="store_true",
                help="Mutualiser les blocs complets du préfixe.",
            )
        else:
            p.add_argument(
                option, type=int, default=valeur, help="Par défaut %(default)s"
            )
    args = p.parse_args()
    try:
        r = budget(**vars(args))
    except ValueError as exc:
        p.error(str(exc))
    print("Partage du préfixe", "autorisé" if args.partager else "désactivé")
    print("Volume logique avant partage (Mio)", r["utile"] / MIO)
    print("Blocs physiques", r["blocs"])
    print("Mémoire allouée (Mio)", r["alloue"] / MIO)
    print("Marge après réserve (Mio)", r["libre"] / MIO)
    print(
        "Budget insuffisant"
        if r["croissance"] is None
        else f"Positions supplémentaires par requête {r['croissance']}"
    )
