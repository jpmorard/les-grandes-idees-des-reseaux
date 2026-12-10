# Statistiques des mesures réseau

## Moyenne, médiane et p95

La moyenne répartit le délai total sur les requêtes. Pour 100 délais classés du plus court au plus long, la médiane est la moyenne des valeurs de rangs 50 et 51. Le p95 est ici la 95e valeur. Au moins 95 % des délais ne dépassent pas ce seuil.

| 100 délais par série | Moyenne | Médiane | p95 |
| --- | ---: | ---: | ---: |
| A · 100 délais à 20 ms | 20 ms | 20 ms | 20 ms |
| B · 90 à 10 ms, 10 à 110 ms | 20 ms | 10 ms | 110 ms |

La moyenne vaut 20 ms dans les deux séries. Dans la série B, 10 requêtes sur 100 prennent 110 ms. Le p95 fait apparaître ce groupe tardif.

**Deux usages de 95 %.** Le p95 est un seuil pour les délais individuels. Répétée sous ses hypothèses, la procédure d’intervalle de confiance à 95 % couvre la moyenne de la population dans environ 95 % des cas (p. 37).

## Taille et représentativité de l’échantillon

Mille mesures prises la nuit renseignent sur la nuit. Pour estimer le délai moyen d’une journée, mesurez aussi aux heures de pointe. Si vous cherchez la moyenne par requête, pondérez chaque créneau par sa part des requêtes. La taille de l’échantillon joue sur la précision. Le protocole détermine quelles situations sont couvertes.

## Corrélation et causalité

La corrélation décrit une association. Un site très fréquenté peut avoir plus de routeurs et acheminer plus de trafic. Pour tester l’effet d’un routeur supplémentaire sur le trafic acheminé, comparez les deux configurations sur le même réseau, à charge offerte identique.
