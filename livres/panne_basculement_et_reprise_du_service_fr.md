# Panne, basculement et reprise du service

Un lien tombe à 0 ms. Le message qui annonce son retrait est perdu. Un rappel est reçu à 12 ms par les deux routeurs comparés. Ces temps et les suivants sont fictifs.

## Mesurer trois instants différents

Le routeur A a déjà préparé le chemin de secours. Il l’active en 1 ms après réception du rappel. Le routeur B doit d’abord recalculer la route, ce qui prend 7 ms, puis l’installer en 1 ms.

| Événement depuis la panne | Secours préparé | Recalcul après le rappel |
|---|---:|---:|
| Avis de panne reçu | 12 ms | 12 ms |
| Route de secours active | 13 ms | 20 ms |
| Premier paquet reçu via le secours | 28 ms | 28 ms |

## Expliquer l’arrivée du premier paquet

Le premier paquet test arrive au routeur à 25 ms. Le chemin de secours est alors actif dans les deux cas. Avec 3 ms de trajet jusqu’au récepteur, le paquet arrive à 28 ms.

Si on ajoute un paquet à 17 ms, il arrive à 20 ms via le secours préparé. Dans le cas du recalcul, ce paquet est abandonné faute de route active à 17 ms. Le paquet de 25 ms arrive toujours à 28 ms par ce chemin.

Pour comparer les méthodes, fixez l’heure de réception de l’avis, les paquets offerts, les files et les délais du chemin. Relevez l’activation et le premier paquet reçu sur la même échelle de temps.

[Revenir à « Convergence » dans Réseaux, p. 117](https://raw.githubusercontent.com/jpmorard/les-grandes-idees-des-reseaux/main/livres/Reseaux_Concevoir_experimenter_et_verifier_fr.pdf#page=118)
