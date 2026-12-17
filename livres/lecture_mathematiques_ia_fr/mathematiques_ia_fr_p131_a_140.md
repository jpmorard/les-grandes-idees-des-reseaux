# Lire les mathématiques de l’IA · pages 131 à 140

## Page 131

**Qu’est-ce qui grandit au carré ?**

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-130)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-132)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_budget_et_inference_fr.ipynb) · [Script Python](../simulateur_cache_kv_fr.py)

[![Page 131 · Qu’est-ce qui grandit au carré ?](pages/mathematiques_ia_fr_p131.webp)](pages/mathematiques_ia_fr_p131.webp)

<details>
<summary>Faut-il stocker tous les produits entre jetons ?</summary>

Le calcul par blocs peut éviter la matrice complète en mémoire. L’attention dense garde un nombre quadratique de paires.

</details>

[← Page précédente](mathematiques_ia_fr_p121_a_130.md#page-130)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-132)

---

## Page 132

**Construire une softmax par blocs**

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-131)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-133)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_budget_et_inference_fr.ipynb) · [Script Python](../simulateur_cache_kv_fr.py)

[![Page 132 · Construire une softmax par blocs](pages/mathematiques_ia_fr_p132.webp)](pages/mathematiques_ia_fr_p132.webp)

<details>
<summary>Peut-on moyenner les softmax calculées par bloc ?</summary>

Chaque bloc a son propre dénominateur. Pour une normalisation globale il faut combiner les sommes avec une échelle commune.

</details>

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-131)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-133)

---

## Page 133

**Mesurer une réponse complète**

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-132)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-134)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_budget_et_inference_fr.ipynb) · [Script Python](../simulateur_cache_kv_fr.py)

[![Page 133 · Mesurer une réponse complète](pages/mathematiques_ia_fr_p133.webp)](pages/mathematiques_ia_fr_p133.webp)

<details>
<summary>Et si les réponses avaient des longueurs différentes ?</summary>

Le débit par jeton et la durée totale répondent à deux questions. Indiquez la taille des entrées et les longueurs générées.

</details>

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-132)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-134)

---

## Page 134

**Décider avec une marge de mémoire**

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-133)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-135)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_budget_et_inference_fr.ipynb) · [Script Python](../simulateur_cache_kv_fr.py)

[![Page 134 · Décider avec une marge de mémoire](pages/mathematiques_ia_fr_p134.webp)](pages/mathematiques_ia_fr_p134.webp)

<details>
<summary>Une allocation moyenne qui tient en mémoire suffit-elle ?</summary>

Une pointe d’utilisation simultanée peut dépasser la capacité. Comparez le maximum prévu au budget disponible.

</details>

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-133)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-135)

---

## Page 135

**Combien coûte une réponse effectivement utile ?**

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-134)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-136)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_cout_du_calcul_ia_fr.ipynb)

[![Page 135 · Combien coûte une réponse effectivement utile ?](pages/mathematiques_ia_fr_p135.webp)](pages/mathematiques_ia_fr_p135.webp)

<details>
<summary>Et si la moitié des réponses était inutilisable ?</summary>

À dépense totale fixée, diviser par la moitié du nombre de réponses double le coût moyen par réponse utile.

</details>

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-134)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-136)

---

## Page 136

**Réserver le calcul aux cas difficiles**

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-135)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-137)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-285) · [Notebook Python](../tp_cout_du_calcul_ia_fr.ipynb)

[![Page 136 · Réserver le calcul aux cas difficiles](pages/mathematiques_ia_fr_p136.webp)](pages/mathematiques_ia_fr_p136.webp)

<details>
<summary>Et si le tri des cas difficiles coûtait déjà trop cher ?</summary>

Ajoutez le coût du tri et celui des erreurs d’orientation. Comparez au traitement direct de toutes les demandes.

</details>

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-135)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-137)

---

## Page 137

**Q17 · Hypothèses, quantificateurs et démonstrations**

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-136)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-138)

[Corrigé de Q17](mathematiques_ia_fr_p291_a_300.md#page-292) · [Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-286)

[![Page 137 · Q17 · Hypothèses, quantificateurs et démonstrations](pages/mathematiques_ia_fr_p137.webp)](pages/mathematiques_ia_fr_p137.webp)

<details>
<summary>Peut-on échanger « pour tout » et « il existe » ?</summary>

Chaque entier admet un entier plus grand. Aucun entier ne dépasse à lui seul tous les entiers. L’ordre change la portée de l’affirmation.

</details>

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-136)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-138)

---

## Page 138

**Q21 · Ouvrir une thèse et trouver son chemin**

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-137)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-139)

[Corrigé de Q21](mathematiques_ia_fr_p291_a_300.md#page-292) · [Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-286)

[![Page 138 · Q21 · Ouvrir une thèse et trouver son chemin](pages/mathematiques_ia_fr_p138.webp)](pages/mathematiques_ia_fr_p138.webp)

<details>
<summary>Et si le résultat du résumé avait une condition cachée ?</summary>

Retrouvez le théorème, ses hypothèses et le domaine des données. Reprenez ensuite la conclusion en conservant ces restrictions.

</details>

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-137)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-139)

---

## Page 139

**Pourquoi le mot le plus probable peut être faux**

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-138)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-140)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-286) · [Notebook Python](../tp_raisonnement_et_verification_fr.ipynb)

[![Page 139 · Pourquoi le mot le plus probable peut être faux](pages/mathematiques_ia_fr_p139.webp)](pages/mathematiques_ia_fr_p139.webp)

<details>
<summary>Le mot le plus probable exprime-t-il toujours un fait ?</summary>

Le modèle prévoit une suite de texte. Une proposition fréquente peut être fausse. Vérifiez le fait dans une source pertinente.

</details>

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-138)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p131_a_140.md#page-140)

---

## Page 140

**Le meilleur premier choix peut fermer une piste**

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-139)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p141_a_150.md#page-141)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-286) · [Notebook Python](../tp_raisonnement_et_verification_fr.ipynb)

[![Page 140 · Le meilleur premier choix peut fermer une piste](pages/mathematiques_ia_fr_p140.webp)](pages/mathematiques_ia_fr_p140.webp)

<details>
<summary>Le meilleur début garantit-il la meilleure suite ?</summary>

Un début de probabilité 0,6 suivi d’une transition à 0,5 donne 0,30. Un autre à 0,4 puis 0,9 donne 0,36.

</details>

[← Page précédente](mathematiques_ia_fr_p131_a_140.md#page-139)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p141_a_150.md#page-141)

---
