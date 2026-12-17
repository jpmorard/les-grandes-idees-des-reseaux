# Quels chiffres le capteur peut-il reconnaître ?

Un appareil photographie un afficheur à sept segments. Pour alléger la transmission, il envoie seulement deux entiers. H compte les barres horizontales allumées et V les verticales. La position des barres se perd en chemin.

![Les dix chiffres. Les barres horizontales allumées sont en bleu, les verticales en vert. Les traits fins gris sont éteints.](dix_chiffres_sur_sept_segments_fr.svg)

## 1   Faites le travail du capteur

Le 0 donne le couple (2, 4) et le 1 donne (0, 2). Complétez la liste des couples (H, V). Regroupez les chiffres qui envoient le même message.

## 2   Pariez sur le meilleur score possible

Les dix chiffres sont équiprobables. Le modèle reçoit uniquement le couple (H, V) et doit annoncer un chiffre. Une réponse exacte vaut un point. Une erreur vaut zéro. Quel taux de réussite maximal peut-il espérer en moyenne ?

Votre collègue propose de collecter un million d’images supplémentaires avec la même transmission. Une autre personne propose un modèle plus puissant. Que leur répondez-vous ? Justifiez d’abord une limite, puis trouvez une règle qui l’atteint.

## 3   Choisissez une mesure supplémentaire

Le capteur peut ajouter un bit au message. Ce bit indique si la barre en bas à gauche est allumée. Reprenez vos groupes. Quel score maximal obtenez-vous maintenant ? Un seul bit, mieux choisi, aurait-il permis un score parfait ?

> Vous disposez encore d’un bit. Quelle barre faut-il regarder pour lever la dernière ambiguïté ? Trouvez deux réponses possibles sur le dessin.

## 4   Changez la fréquence des chiffres

Revenez aux seuls comptages H et V. Sur 100 lectures, le 2 apparaît 20 fois, le 3 et le 5 apparaissent chacun 5 fois, et chacun des sept autres chiffres apparaît 10 fois. Quelle réponse donner pour (3, 2) ? Quel score pouvez-vous atteindre sur ces 100 lectures ?

Le comptage des barres s’inspire du Kangourou 2024, sujet C, question 18. Le capteur, le score maximal et le choix des bits sont les questions de ce défi.

# La limite vient de ce que voit le modèle

## Sept messages pour dix chiffres

Le 2, le 3 et le 5 ont chacun trois horizontales et deux verticales. Le 6 et le 9 partagent aussi un message. Voici tous les groupes, avec les chiffres correspondants à droite.

$$(2,4)\to 0\qquad (0,2)\to 1\qquad (3,2)\to 2,3,5\qquad (1,3)\to 4$$

$$(3,3)\to 6,9\qquad (1,2)\to 7\qquad (3,4)\to 8$$

Une règle fixe doit donner la même réponse à tout un groupe. Elle peut donc réussir pour au plus un chiffre par groupe. Choisir le plus petit de chaque groupe atteint cette limite. Sur dix chiffres équiprobables, le meilleur taux moyen est donc de 7/10, soit 70 %.

Tirer la réponse au sort ne fait pas mieux. Dans le groupe des trois, par exemple, les chances d’annoncer 2, 3 ou 5 totalisent au plus 1. Comme chacun survient avec probabilité 1/10, la contribution du groupe au score reste au plus 1/10.

## Un bit fait-il la différence ?

Regardez la barre en bas à gauche. Elle isole le 2, qui la possède, du 3 et du 5. Elle sépare aussi le 6 du 9. On passe de sept à neuf messages, donc à 90 %. Un bit ne peut partager le groupe des trois qu’en deux. Un seul bit ne suffit donc jamais à tout reconnaître.

Pour séparer enfin 3 et 5, il suffit d’observer la barre en haut à gauche, allumée sur le 5, ou celle en haut à droite, allumée sur le 3. Avec deux bits bien choisis, les dix messages sont distincts.

## Et si les chiffres changent de fréquence ?

Pour le message (3, 2), répondre 2 rapporte 20 points. Répondre 3 ou 5 en rapporte seulement 5. On ajoute 10 points en choisissant le 6 ou le 9, puis 50 pour les cinq chiffres isolés, soit 80 points sur 100.

> Apprendre sur davantage d’exemples aide à estimer les fréquences. Pour distinguer deux chiffres qui envoient le même message, il faut une information qui les sépare.

À la page 232, plusieurs règles convenaient aux mêmes exemples. Ici, le même message exige tantôt la réponse 2, tantôt la réponse 3 ou 5. Aucune règle qui ne lit que ce message ne peut réussir à tous les coups.
