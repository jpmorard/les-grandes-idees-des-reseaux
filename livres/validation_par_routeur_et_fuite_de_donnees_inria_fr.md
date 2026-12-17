# Un routeur inconnu change-t-il le score ?

Quatre routeurs fournissent chacun deux mesures. Pour isoler l’effet du découpage, les deux mesures d’un appareil sont identiques. A et B donnent 10 millisecondes. C et D donnent 30 millisecondes.

Un modèle mémorise le délai moyen de chaque routeur rencontré pendant l’apprentissage. Pour un appareil inconnu, il répond par la moyenne de toutes les observations d’apprentissage.

## 1   Deux découpages, les mêmes huit mesures

![Chaque ligne montre les deux mesures des quatre routeurs. On sépare d’abord les mesures de chaque routeur, puis on réserve entièrement B et D pour le test.](deux_decoupages_des_mesures_par_routeur_fr.svg)

Dans le premier découpage, la première mesure de chaque routeur sert à apprendre et la seconde à tester. Dans le second, on apprend sur toutes les mesures de A et C. On teste sur toutes celles de B et D.

Calculez l’erreur absolue moyenne de test dans les deux cas. Comparez au modèle de référence qui répond toujours par la moyenne des délais d’apprentissage.

> Vous déployez le modèle sur un cinquième routeur. Lequel des deux scores vous renseigne le mieux ? Et pour une nouvelle lecture de A ?

## 2   Une autre manière de voir les réponses

Huit essais ont chacun une étiquette qui vaut 0 ou 1 à chances égales, indépendamment des autres. Une table préparée à l’avance contient toutes les colonnes possibles de huit bits. On choisit celle qui coïncide le mieux avec les huit étiquettes. Ensuite seulement, on réserve les quatre dernières lignes au test.

Combien de colonnes y a-t-il ? Quel score la colonne retenue obtient-elle au test ? Que se passe-t-il si on la choisit uniquement sur les quatre premières lignes ?

D’après le cours de l’Inria sur scikit-learn, regroupement des observations et exercice 1 de sélection des variables. Les deux jeux de données sont construits ici.

# Séparer les données avant de choisir

## Que connaissait déjà le modèle ?

Dans les deux découpages, le délai moyen d’apprentissage est 20 ms. La référence se trompe donc de 10 ms sur chaque observation de test.

Si chaque routeur figure des deux côtés, le modèle a déjà mémorisé sa mesure. Il répond 10 pour A et B, 30 pour C et D. Il obtient une erreur nulle. Ce test représente un usage sur des appareils connus, dans les conditions très stables de l’exemple.

Si B et D sont entièrement réservés, le modèle répond 20 aux deux. Il se trompe de 10 ms chaque fois, comme la référence. Le gain disparaît. On mesure ici la capacité à traiter un nouvel appareil.

## Quand le choix d’une colonne révèle les étiquettes

Chacune des huit positions peut prendre deux valeurs. Parmi les 256 colonnes, l’une reproduit exactement les huit étiquettes, quel que soit le résultat du tirage. Sa sélection utilise donc déjà les réponses du futur test. On observe quatre succès sur quatre sur ces lignes, même si les étiquettes sont tirées à pile ou face.

Sur les seules quatre premières lignes, seize colonnes conviennent. Fixons à l’avance une règle de départage, par exemple la première dans l’ordre du tableau. Pour cette colonne, chaque étiquette cachée reste imprévisible. Notons S le nombre de succès sur ces quatre lignes.

$$2^8=256\qquad 2^{8-4}=16\qquad E[S]=4\times\frac{1}{2}=2$$

On attend deux réponses justes sur quatre. Un tirage particulier peut encore donner quatre succès. Leur probabilité vaut alors un seizième.

## Un protocole à refaire sur chaque partage

Si le déploiement porte sur des routeurs inconnus, réservez des routeurs entiers. Sur la partie restante, recommencez la séparation par appareils pour chaque étape de validation. Apprenez les transformations et sélectionnez les variables sur la fraction d’apprentissage de chaque partage.

> Figez toute la procédure avant d’ouvrir le test final. Pour des prévisions dans le futur, vérifiez aussi l’ordre des dates et la disponibilité réelle des mesures.
