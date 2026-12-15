# De la donnée à la décision : les pièges de la science des données

[Télécharger les sept expériences Python](de_la_donnee_a_la_decision_pieges_de_la_science_des_donnees_fr.py)

Depuis le répertoire livres, lancez `python3 de_la_donnee_a_la_decision_pieges_de_la_science_des_donnees_fr.py` avec Python 3.9 ou une version ultérieure. Les appels indiqués dans les exercices sont modifiables dans le fichier.

## 1. Un million de mesures, et toujours un biais

Un opérateur veut connaître le délai moyen par requête sur une journée. Pour contrôler son système de collecte, il dispose exceptionnellement du journal complet. On y compte 60 % de requêtes en heures creuses et 40 % en pointe. Le délai moyen vaut respectivement 10 et 50 millisecondes (ms).

### Que voit la sonde ?

La sonde enregistre 90 requêtes en heures creuses pour 10 en pointe. Dans chaque groupe, elle retrouve exactement le bon délai moyen. Calculez la moyenne qu’elle affiche, puis celle du journal complet. Que change la répétition de cette collecte 10 000 fois ?

**Délai moyen par requête**

- 100 mesures — 14 ms
- 1 million de mesures — 14 ms
- Journal complet — 26 ms

### Corrigé · Compter les requêtes que l’on veut décrire

La sonde affiche (90 × 10 + 10 × 50) / 100 = 14 ms. Le journal donne 0,60 × 10 + 0,40 × 50 = 26 ms. L’écart de 12 ms provient du trop petit nombre de requêtes lentes dans la collecte.

Multiplier les deux effectifs par 10 000 laisse leur proportion intacte. Une collecte plus longue peut réduire les fluctuations aléatoires tout en conservant ce biais de sélection.

**Avant de calculer, précisez qui a une chance d’être observé.**

### À essayer

Reproduisez les calculs des pages 76 à 82 avec le fichier Python associé au chapitre dans le répertoire livres. Aucun téléchargement de données ni aucune bibliothèque externe ne sont nécessaires. Les sept situations sont fictives.

Python · `selection(10000)` — Remplacez 10 000 par 1 et comparez.

### Pour vérifier votre raisonnement

Pourquoi la sonde peut-elle être précise et pourtant se tromper ? La précision décrit la dispersion entre répétitions. Une collecte qui exclut toujours les mêmes requêtes peut reproduire fidèlement une moyenne erronée.

## 2. Que cachent les sondes silencieuses ?

Cent sondes surveillent chacune un site. Toutes envoient un paquet d’essai, puis transmettent séparément le résultat. Quatre des 80 comptes rendus reçus indiquent une perte. Les 20 autres comptes rendus manquent.

### Le taux de perte est-il de 5 % ?

Distinguez le paquet d’essai du message qui décrit son sort. Quel est le taux parmi les réponses reçues ? Pour les 100 paquets envoyés, cherchez les deux valeurs extrêmes compatibles avec les observations.

**Pertes sur les 100 essais selon le sort des paquets inconnus**

- Aucune perte inconnue — 4 %
- 10 pertes inconnues — 14 %
- 20 pertes inconnues — 24 %

### Corrigé · Changer de dénominateur

Parmi les répondants, 4 / 80 = 5 %. Si les 20 paquets d’essai sans compte rendu sont arrivés, le taux global vaut 4 / 100. S’ils ont tous été perdus, il vaut 24 / 100. Chaque perte supplémentaire augmente le taux d’un point.

**Les données seules situent le taux entre 4 % et 24 %.**

Ces bornes décrivent ce qui est possible. Elles ne constituent pas un intervalle de confiance à 95 %. Retenir 5 % pour tout le réseau suppose ici que les sites silencieux ont le même taux de perte que les autres.

### Quelle mesure ajouter ?

Si la congestion retarde aussi les comptes rendus, les sites les plus touchés risquent de disparaître du bilan. Conservez localement le résultat horodaté et récupérez-le après rétablissement du service. Une valeur manquante doit rester distincte d’un zéro.

Python · `silences(10)` — Combien de pertes inconnues donneraient 5 % ?

### Pour vérifier votre raisonnement

Pour obtenir cinq pertes sur cent, une seule des vingt sondes silencieuses doit signaler une perte. Remplacer tous les silences par des succès revient à choisir la borne basse sans preuve.

## 3. Rendre à la pointe son vrai poids

Reprenons les 100 mesures de la page 76. La sonde a retenu 90 requêtes à 10 ms en moyenne et 10 à 50 ms. Un compteur indépendant donne la part réelle des requêtes en pointe, soit 40 %. Comment corriger la moyenne sans rejouer la journée ?

### Construire une population de 100 requêtes

Sur 100 requêtes représentatives, il en faudrait 60 en heures creuses et 40 en pointe. Par quel nombre faut-il multiplier chacune des 90 observations du premier groupe ? Et chacune des 10 autres ?

**Délai moyen selon la part de requêtes en pointe**

- 10 % · collecte brute — 14 ms
- 40 % · journée étudiée — 26 ms
- 50 % · autre journée — 30 ms

### Corrigé · Un poids par observation

En heures creuses, le poids vaut 60 / 90 = 2/3. En pointe, il vaut 40 / 10 = 4. La somme des poids vaut 90 × 2/3 + 10 × 4 = 100. C’est par cette somme que l’on divise le total pondéré des délais.

**Délai corrigé = (60 × 10 + 40 × 50) / 100 = 26 ms.**

Cette méthode s’appelle la post-stratification. On répartit les observations en groupes après la collecte, puis on rétablit les proportions connues de la population.

### Quand la correction échoue-t-elle ?

Si la sonde omet les requêtes les plus lentes au sein même de la pointe, les 50 ms mesurées peuvent être trop faibles. Le poids 4 amplifie aussi cette erreur. Si aucune requête de pointe n’est observée, la formule demanderait de diviser par zéro.

Python · `ponderation(0.5)` — Expliquez pourquoi on obtient 30 ms.

### Pour vérifier votre raisonnement

Pour une moyenne par minute, il faudrait pondérer par le nombre de minutes. La part des requêtes répond à une autre question. Décidez de l’unité avant de choisir vos poids.

[ENSAE Paris · Sondages 3A, pondération et non-réponse](https://www.ensae.fr/courses/143)

## 4. Un modèle souple peut-il coûter plus cher ?

Pour une charge donnée, le délai moyen réel vaut 20 ms. On entraîne deux modèles sur quatre jeux de données possibles, supposés équiprobables. On demande à chaque modèle de prévoir ce même délai moyen après chaque entraînement.

### Lequel choisir pour cette charge ?

Le modèle lissé prédit toujours 22 ms. Le modèle souple prédit successivement 14, 18, 22 et 26 ms. Calculez la moyenne de chaque série, puis la moyenne des carrés des écarts à 20. Pourquoi les deux critères conduisent-ils à des choix différents ?

**Prévisions du modèle souple à charge identique**

- Entraînement 1 — 14 ms
- Entraînement 2 — 18 ms
- Entraînement 3 — 22 ms
- Entraînement 4 — 26 ms

### Corrigé · Séparer le décalage et la dispersion

Le biais est la différence entre la prévision moyenne et la cible. Le modèle lissé a un biais de +2 ms. Ses prévisions ne varient pas. Son erreur quadratique moyenne vaut 2² = 4 ms².

Le modèle souple tombe juste en moyenne. Ses écarts valent −6, −2, +2 et +6 ms. Leur moyenne est nulle, mais la moyenne de leurs carrés vaut (36 + 4 + 4 + 36) / 4 = 20 ms². C’est aussi sa variance dans cet exemple.

**Pour une cible fixe, erreur quadratique moyenne = biais² + variance.**

### Que prédira-t-on demain ?

Pour estimer la moyenne à cette charge, le modèle lissé gagne. Pour prévoir le délai d’une requête future indépendante, il faut aussi compter la variance des délais individuels à cette charge. Même une prévision exacte de leur moyenne laisse cette incertitude.

Python · `decomposition([19, 21, 19, 21])` — Quel modèle gagne maintenant ?

### Pour vérifier votre raisonnement

Les prévisions 19, 21, 19 et 21 ms ont un biais nul et une variance de 1 ms². Elles battent les deux modèles précédents. La souplesse seule ne détermine pas la qualité.

## 5. Le routeur a-t-il réduit le délai ?

On ajoute un routeur au site A. Son délai moyen passe de 50 à 38 ms. Pendant la même période, un site B comparable conserve son équipement et passe de 40 à 34 ms. Les deux sites ont connu une baisse du trafic.

### Quelle comparaison manque-t-il ?

On aimerait connaître le délai du site A après la baisse du trafic si le routeur n’avait pas été installé. Cette situation hypothétique est le contrefactuel. Estimez-la en supposant que, sans intervention, les deux délais auraient évolué du même nombre de millisecondes.

**Délai du site A · la deuxième barre est une estimation**

- Avant — 50 ms
- Après, sans ajout — 44 ms
- Après, observé — 38 ms

### Corrigé · Comparer deux variations

Le délai de B a diminué de 6 ms. On reporte cette variation sur A. Sans ajout, on aurait attendu 50 − 6 = 44 ms. L’écart entre les 38 ms observées et ces 44 ms donne une estimation de l’effet du routeur.

**Différence des différences = (38 − 50) − (34 − 40) = −6 ms.**

Sur les 12 ms gagnées à A, cette méthode en attribue 6 au routeur. Cette interprétation repose sur l’hypothèse de tendances parallèles en l’absence d’intervention.

### Comment mettre cette hypothèse à l’épreuve ?

Comparez les trajectoires avant l’installation, la charge offerte et les types de requêtes. Vérifiez que le nouveau routeur ne détourne pas du trafic de B. Des tendances passées similaires rendent l’hypothèse plausible sans la démontrer. Une mise à jour propre au site A le même jour brouillerait l’interprétation.

Python · `effet((50, 38), (40, 30))` — Le gain attribué au routeur tombe à 2 ms.

### Pour vérifier votre raisonnement

Si le site B passe de 40 à 30 ms, il gagne 10 ms. La baisse de 12 ms au site A ne laisse alors que 2 ms attribuables au routeur, sous la même hypothèse.

## 6. Le modèle a-t-il vieilli ?

Un classifieur de congestion se trompe sur 5 % des minutes en heures creuses et 25 % des minutes de pointe. En janvier, 10 % des minutes observées sont en pointe. En juin, cette part passe à 60 %. La règle de décision est restée identique.

### Prévoir le taux d’erreur de juin

Raisonnez sur 1 000 minutes par mois. Combien d’erreurs attendez-vous en janvier et en juin si les taux propres à chaque groupe restent stables ? En juin, on constate finalement 230 erreurs. Peut-on tout expliquer par le calendrier ?

**Taux d’erreur sur l’ensemble des minutes**

- Janvier — 7 %
- Juin, taux stables — 17 %
- Juin, taux observés — 23 %

### Corrigé · Recalculer à composition constante

En janvier, on attend 900 × 0,05 + 100 × 0,25 = 70 erreurs. En juin, avec les mêmes taux par groupe, on en attend 400 × 0,05 + 600 × 0,25 = 170. La composition des observations suffit à expliquer un passage de 7 à 17 %.

**Sur les 16 points de hausse, 10 viennent du changement de composition.**

Si le taux en heures creuses reste à 5 %, les 400 minutes creuses donnent 20 erreurs. Il reste 210 erreurs pour 600 minutes de pointe, soit 35 %. Cette hausse de 10 points en pointe ajoute 0,60 × 10 = 6 points au taux global.

### Que vérifier avant de réentraîner ?

Contrôlez la définition d’une congestion, les horodatages et les capteurs. Comparez ensuite les erreurs à charge comparable. Une évolution à l’intérieur d’un groupe peut aussi venir d’un changement des requêtes qui le composent.

Python · `derive(0.6, 0.35)` — Reprenez le calcul avec 25 % d’erreur en pointe.

### Pour vérifier votre raisonnement

Inversez le raisonnement. Avec 60 % de minutes en pointe et des taux inchangés, on attend 17 % d’erreurs. La prévision de janvier à 7 % ne constitue plus une référence adaptée.

## 7. Deux points de plus, est-ce convaincant ?

Deux classifieurs A et B répondent aux mêmes 1 000 cas indépendants. Un gain signifie que B corrige une erreur de A. Une perte signifie que B se trompe là où A avait raison. Dans deux expériences, B gagne deux points d’exactitude. La preuve est-elle aussi solide ?

### Compter les désaccords

Dans la première expérience, B gagne 20 fois et ne perd jamais. Dans la seconde, il gagne 60 fois et perd 40 fois. Les autres cas ne changent pas le bilan. Comparez le solde des gains et le nombre de cas sur lesquels les deux règles se départagent.

**Cas où un seul modèle répond juste**

- Expérience 1 — 20 cas
- Expérience 2 — 100 cas

### Corrigé · Imaginer des gains et des pertes à pile ou face

Dans les deux cas, le solde vaut 20 sur 1 000. Sous l’hypothèse d’égalité des taux d’erreur, chaque désaccord indépendant a une chance sur deux de favoriser B. Pour 20 désaccords, les deux résultats extrêmes ont une probabilité totale de 2 / 1 048 576, soit environ 0,0000019.

Pour 100 désaccords, on additionne les probabilités de 0 à 40 gains et de 60 à 100 gains. Le test exact bilatéral de McNemar donne une valeur p de 0,0569. Au seuil de 5 % fixé à l’avance, seule la première expérience conduit à rejeter l’égalité. La seconde ne prouve pas l’équivalence.

**Un même gain net peut masquer des nombres de désaccords très différents.**

### La décision doit-elle aussi arriver à temps ?

Dans leur projet avec Criteo, quatre élèves de l’ENSAE Paris ont retenu une régression logistique. Leur médiane de 38 ms ne suffit pas à garantir que chaque prédiction arrive en moins de 50 ms. Mesurez aussi la part des réponses hors délai. Les données privées du projet ne sont pas utilisées ici.

Python · `test_apparie(60, 40)` — Comparez avec test_apparie(20, 0).

### Pour vérifier votre raisonnement

La valeur p donne, sous l’hypothèse testée, la probabilité d’un écart au moins aussi extrême. Si les cas sont des minutes successives d’une même panne, leur dépendance peut invalider ce calcul.

[D. Allouche, D. Amar, R. Boustany et N. Boyer · Projet Criteo, ENSAE Paris, 2019–2020](https://github.com/dan-allouche-qf/click-prediction-criteo)
