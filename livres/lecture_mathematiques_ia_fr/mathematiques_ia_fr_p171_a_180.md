# Lire les mathématiques de l’IA · pages 171 à 180

## Page 171

**Une droite parfaite à trois heures du matin**

[← Page précédente](mathematiques_ia_fr_p161_a_170.md#page-170)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-172)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-287) · [Notebook Python](../tp_regression_lineaire_qualite_echantillon_fr.ipynb)

[![Page 171 · Une droite parfaite à trois heures du matin](pages/mathematiques_ia_fr_p171.webp)](pages/mathematiques_ia_fr_p171.webp)

<details>
<summary>Une droite exacte de nuit garantit-elle le délai en pointe ?</summary>

Non. Une saturation peut n’apparaître qu’aux fortes charges. Mesurez en pointe avant de vous prononcer sur cette zone.

</details>

[← Page précédente](mathematiques_ia_fr_p161_a_170.md#page-170)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-172)

---

## Page 172

**Une seule mesure change la pente**

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-171)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-173)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-287) · [Notebook Python](../tp_regression_lineaire_qualite_echantillon_fr.ipynb)

[![Page 172 · Une seule mesure change la pente](pages/mathematiques_ia_fr_p172.webp)](pages/mathematiques_ia_fr_p172.webp)

<details>
<summary>Et si la mesure influente était exacte ?</summary>

Vérifiez le contexte de collecte. Comparez les ajustements avec et sans le point avant de retenir ou d’écarter un régime.

</details>

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-171)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-173)

---

## Page 173

**Un excellent score pour quelle population ?**

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-172)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-174)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-287) · [Notebook Python](../tp_regression_lineaire_qualite_echantillon_fr.ipynb)

[![Page 173 · Un excellent score pour quelle population ?](pages/mathematiques_ia_fr_p173.webp)](pages/mathematiques_ia_fr_p173.webp)

<details>
<summary>Et si les mesures de test venaient du même créneau ?</summary>

Le score renseigne sur ce créneau. Pour couvrir la journée, réservez des observations représentatives des autres heures.

</details>

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-172)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-174)

---

## Page 174

**Quelle droite garder pour le service ?**

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-173)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-175)

[Planche illustrée](mathematiques_ia_fr_p281_a_290.md#page-290) · [Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-287) · [Notebook Python](../tp_regression_lineaire_qualite_echantillon_fr.ipynb)

[![Page 174 · Quelle droite garder pour le service ?](pages/mathematiques_ia_fr_p174.webp)](pages/mathematiques_ia_fr_p174.webp)

**Même droite, même erreur en service ?**

![Pour la droite de nuit, l’erreur absolue moyenne est nulle en heures creuses et vaut 18 ms en pointe. Quand la part de pointe passe de 0 à 40 puis 50 %, l’erreur devient 0, 7,2 puis 9 ms.](../erreur_du_modele_selon_la_part_de_pointe_fr.svg)

On garde les erreurs moyennes par régime mesurées à la page 174. Si la proportion de requêtes en pointe vaut p, la moyenne pondérée vaut (1 - p) × 0 + p × 18 ms. Pour 40 % de requêtes en pointe, on obtient 7,2 ms. Cette extrapolation suppose que les deux erreurs par régime restent stables. Pourrait-on les estimer toutes deux avec la seule collecte de nuit ?

[Approfondir avec Dive into Deep Learning](https://d2l.ai/chapter_linear-classification/environment-and-distribution-shift.html)

<details>
<summary>Un meilleur score moyen suffit-il au contrat ?</summary>

Une moyenne peut masquer un dépassement en pointe. Vérifiez séparément chaque critère annoncé.

</details>

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-173)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-175)

---

## Page 175

**Deux anneaux qu’aucune droite ne sépare**

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-174)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-176)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-287) · [Notebook Python](../tp_svm_dimension_et_astuce_du_noyau_fr.ipynb)

[![Page 175 · Deux anneaux qu’aucune droite ne sépare](pages/mathematiques_ia_fr_p175.webp)](pages/mathematiques_ia_fr_p175.webp)

<details>
<summary>Et si deux anneaux se recouvraient exactement ?</summary>

Deux entrées identiques de classes différentes restent identiques après toute transformation déterministe des seules coordonnées.

</details>

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-174)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-176)

---

## Page 176

**Une coordonnée pour faire apparaître la marge**

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-175)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-177)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-287) · [Notebook Python](../tp_svm_dimension_et_astuce_du_noyau_fr.ipynb)

[![Page 176 · Une coordonnée pour faire apparaître la marge](pages/mathematiques_ia_fr_p176.webp)](pages/mathematiques_ia_fr_p176.webp)

<details>
<summary>Une coordonnée supplémentaire suffit-elle toujours ?</summary>

Ajouter une constante ne sépare rien de plus. Pour les anneaux concentriques, le carré du rayon apporte une séparation adaptée.

</details>

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-175)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-177)

---

## Page 177

**Du plan au cercle de décision**

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-176)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-178)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-287) · [Notebook Python](../tp_svm_dimension_et_astuce_du_noyau_fr.ipynb)

[![Page 177 · Du plan au cercle de décision](pages/mathematiques_ia_fr_p177.webp)](pages/mathematiques_ia_fr_p177.webp)

<details>
<summary>Et si l’on prenait le milieu des rayons plutôt que des hauteurs ?</summary>

Pour 1 et 3 le rayon médian vaut 2. La hauteur médiane vaut 5, qui correspond au rayon √5 dans le plan.

</details>

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-176)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-178)

---

## Page 178

**L’astuce du noyau**

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-177)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-179)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-287) · [Notebook Python](../tp_svm_dimension_et_astuce_du_noyau_fr.ipynb)

[![Page 178 · L’astuce du noyau](pages/mathematiques_ia_fr_p178.webp)](pages/mathematiques_ia_fr_p178.webp)

<details>
<summary>Toute ressemblance peut-elle servir de noyau ?</summary>

Pour représenter des produits scalaires réels, la matrice doit être symétrique et positive au sens large sur tout ensemble fini.

</details>

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-177)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-179)

---

## Page 179

**Un éléphant parmi cent flux**

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-178)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-180)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-287) · [Notebook Python](../tp_echantillonnage_des_flux_et_des_paquets_fr.ipynb)

[![Page 179 · Un éléphant parmi cent flux](pages/mathematiques_ia_fr_p179.webp)](pages/mathematiques_ia_fr_p179.webp)

<details>
<summary>Et si la sonde tirait des paquets plutôt que des flux ?</summary>

Un flux long obtient plus de chances d’être vu. Une moyenne par paquet et une moyenne par flux ne ciblent pas la même population.

</details>

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-178)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p171_a_180.md#page-180)

---

## Page 180

**Une sonde réglée à 1 %**

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-179)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p181_a_190.md#page-181)

[Atlas des erreurs](mathematiques_ia_fr_p281_a_290.md#page-287) · [Notebook Python](../tp_echantillonnage_des_flux_et_des_paquets_fr.ipynb)

[![Page 180 · Une sonde réglée à 1 %](pages/mathematiques_ia_fr_p180.webp)](pages/mathematiques_ia_fr_p180.webp)

<details>
<summary>Et si les prélèvements étaient parfaitement liés ?</summary>

Si la même décision s’applique à tout le flux, observer au moins un paquet a la probabilité de cette décision unique.

</details>

[← Page précédente](mathematiques_ia_fr_p171_a_180.md#page-179)  ·  [Sommaire](README.md)  ·  [Page suivante →](mathematiques_ia_fr_p181_a_190.md#page-181)

---
