# Les Grandes Idées des Réseaux — lire la collection

<p align="center"><a href="../cover.svg"><img src="../cover.svg" width="420" alt="Couverture générale de l’œuvre Les Grandes Idées des Réseaux"></a></p>

Par Jean-Pierre Morard. Publication mise à jour le 10 décembre 2026.

Quatre livres composent le parcours principal. Le guide mathématique et le complément ENSI peuvent se lire séparément.

<table>
  <tr>
    <td align="center"><a href="La_passion_avant_la_carriere_Parcours_d_un_ingenieur_fr.pdf"><img src="couvertures/La_passion_avant_la_carriere_Parcours_d_un_ingenieur_fr_couverture_fr.png" width="220" alt="Couverture : La passion avant la carrière — Parcours d’un ingénieur"></a><br>Récit</td>
    <td align="center"><a href="Treize_idees_pour_comprendre_les_reseaux_fr.pdf"><img src="couvertures/Treize_idees_pour_comprendre_les_reseaux_fr_couverture_fr.png" width="220" alt="Couverture : Treize idées pour comprendre les réseaux"></a><br>Initiation</td>
    <td align="center"><a href="Reseaux_Concevoir_experimenter_et_verifier_fr.pdf"><img src="couvertures/Reseaux_Concevoir_experimenter_et_verifier_fr_couverture_fr.png" width="220" alt="Couverture : Réseaux — Concevoir, expérimenter et vérifier"></a><br>Ingénierie</td>
  </tr>
  <tr>
    <td align="center"><a href="IA_pour_les_reseaux_De_la_question_a_la_solution_fr.pdf"><img src="couvertures/IA_pour_les_reseaux_De_la_question_a_la_solution_fr_couverture_fr.png" width="220" alt="Couverture : IA pour les réseaux — De la question à la solution"></a><br>Intelligence artificielle</td>
    <td align="center"><a href="Mathematiques_ENSI_1986_option_TA_Sujets_et_corriges_fr.pdf"><img src="couvertures/Mathematiques_ENSI_1986_option_TA_Sujets_et_corriges_fr_couverture_fr.png" width="220" alt="Couverture : Mathématiques ENSI 1986, option TA — Sujets et corrigés"></a><br>Complément ENSI</td>
    <td align="center"><a href="Lire_les_mathematiques_de_l_IA_Notations_et_premiers_articles_fr.pdf"><img src="couvertures/Lire_les_mathematiques_de_l_IA_Notations_et_premiers_articles_fr_apercu_premiere_page_fr.png" width="220" alt="Première page : Lire les mathématiques de l’IA"></a><br>Guide mathématique</td>
  </tr>
</table>

| Livre | Pour qui ? | Pages | Lecture |
|---|---|---:|---|
| La passion avant la carrière — Parcours d’un ingénieur | Récit, rencontres et choix de formation | 45 | [Télécharger le PDF](La_passion_avant_la_carriere_Parcours_d_un_ingenieur_fr.pdf?raw=true) |
| Treize idées pour comprendre les réseaux | Découverte des réseaux | 52 | [Télécharger le PDF](Treize_idees_pour_comprendre_les_reseaux_fr.pdf?raw=true) |
| Réseaux — Concevoir, expérimenter et vérifier | Ingénierie des réseaux et des systèmes | 479 | [Télécharger le PDF](Reseaux_Concevoir_experimenter_et_verifier_fr.pdf?raw=true) |
| IA pour les réseaux — De la question à la solution | Pratique de l’intelligence artificielle | 224 | [Télécharger le PDF](IA_pour_les_reseaux_De_la_question_a_la_solution_fr.pdf?raw=true) |
| Mathématiques ENSI 1986, option TA — Sujets et corrigés | Complément mathématique facultatif | 31 | [Télécharger le PDF](Mathematiques_ENSI_1986_option_TA_Sujets_et_corriges_fr.pdf?raw=true) |
| Lire les mathématiques de l’IA | Reprendre les mathématiques et lire des articles | 150 | [Télécharger le PDF](Lire_les_mathematiques_de_l_IA_Notations_et_premiers_articles_fr.pdf?raw=true) |

Pour découvrir les réseaux : initiation → guide mathématique → intelligence artificielle. Pour concevoir : ingénierie, puis intelligence artificielle selon la question. Pour reprendre une formation : récit → initiation → guide.

Les PDF comportent des sommaires et des liens entre volumes. Pour suivre ces renvois hors ligne, téléchargez les six PDF dans le même dossier.

## Complément visuel sur l’apprentissage automatique

[**ML Solution — les notations expliquées** (SVG en anglais)](ml_solution_notation_en.svg) compare cinq formes d’apprentissage. La quatrième colonne distingue le jeton candidat $x$, l’action disponible $y$ et la notation $\min_F \mathcal{J}$, qui donne la plus petite valeur du score pour des entrées fixées. $\arg\min_F \mathcal{J}$ désigne les modèles qui atteignent cette valeur.

Le guide présente les cinq formes et leurs critères à la page 45.

Le guide présente l’indépendance et la corrélation de Pearson à la page 69. [Voir le schéma](independance_et_correlation_de_pearson_fr.svg) · [Lire le complément](independance_et_correlation_de_pearson_fr.md).

La page 70 compare la moyenne, la médiane et le p95, puis explique l’échantillonnage et la causalité. [Lire le complément sur les statistiques](statistiques_des_mesures_reseau_fr.md).

Page 72, [pourquoi les mêmes corrélations laissent-elles 32,63 points d’écart entre deux taux de réussite ?](correlations_et_performance_de_classification_fr.md)

Pages 73 à 75, [calculez le risque de Bayes et comparez deux règles d’alerte](risque_de_bayes_et_evaluation_des_alertes_fr.md). Poursuivez avec le [TP sur la classification rare](../machine_learning_labs/notebooks/tp_ml_classification_rare.ipynb).

Pages 76 à 82, [De la donnée à la décision : les pièges de la science des données](de_la_donnee_a_la_decision_pieges_de_la_science_des_donnees_fr.md). Sept exercices corrigés et [leurs expériences Python](de_la_donnee_a_la_decision_pieges_de_la_science_des_donnees_fr.py) sur la sélection, les valeurs manquantes, la pondération, le biais et la variance, la causalité, la dérive et la comparaison de modèles.

Pages 83 à 94, [Comprendre les statistiques par l’expérimentation](comprendre_les_statistiques_par_experimentation_fr.md). Neuf exercices de statistique et trois prolongements en apprentissage automatique, avec [douze expériences Python](comprendre_les_statistiques_par_experimentation_fr.py).

Pages 95 à 116, [science des données et décisions réseau](science_des_donnees_et_decisions_reseau_fr.md). Trois chapitres sur le raisonnement statistique, l’incertitude et l’évaluation en conditions réelles, avec [vingt-deux expériences Python](science_des_donnees_et_decisions_reseau_fr.py).

Pages 117 à 150, [apprendre à construire et à évaluer une IA](apprendre_construire_et_evaluer_ia_fr.md). Les cinq notebooks proposent 34 exercices corrigés. Inscrivez votre prédiction avant chaque calcul. Les exemples sont fictifs et utilisables hors ligne avec un noyau Python 3.9 ou ultérieur.

- Pages 117 à 124 · [Construire son premier réseau de neurones](tp_neurone_et_apprentissage_fr.ipynb)
- Pages 125 à 132 · [Comprendre les mécanismes du raisonnement artificiel](tp_raisonnement_et_verification_fr.ipynb)
- Pages 133 à 138 · [Apprendre à vérifier et à contredire une IA](tp_audit_des_reponses_ia_fr.ipynb)
- Pages 139 à 144 · [Mesurer le coût réel de l’intelligence artificielle](tp_cout_du_calcul_ia_fr.ipynb)
- Pages 145 à 150 · [S’autoévaluer et démontrer sa compréhension](tp_autoevaluation_ia_fr.ipynb)

Schéma de Jean-Pierre Morard, adapté du [schéma AGILAB](https://github.com/ThalesGroup/agilab/blob/da89b431024b550306845fb6b0235532b2e5e464/docs/source/diagrams/learning-y-from-x.svg). La licence BSD 3-Clause est reproduite dans le fichier SVG.

## Schémas et fiches de calcul

- **Analyse en composantes principales.** Deux observations ont la même projection sur le premier axe. Guide mathématique, p. 71, avec un renvoi depuis la p. 39. [Voir le schéma](projection_acp_deux_points_fr.svg).
- **Incertitude par affirmation.** Trois façons de repérer un détail à vérifier dans une réponse. *IA pour les réseaux*, p. 223, avec un renvoi depuis la p. 126. [Voir la figure](spanuq_incertitude_par_affirmation_fr.svg). Adaptation française de la figure 1 de Yimeng Zhang et al., [*SpanUQ*](https://arxiv.org/abs/2607.05721v3), sous [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).
- **5G non autonome et autonome.** Le rôle de la station principale et du cœur dans les options 3 et 2. *Réseaux*, p. 474, avec un renvoi depuis la p. 112. [Voir le schéma](architecture_5g_nsa_sa_fr.svg).
- **Du Doppler à la décision de routage.** Un exemple chiffré relie le décalage de fréquence à la préparation d’un chemin de secours. *Réseaux*, p. 475, avec un renvoi depuis la p. 283. [Lire la fiche](doppler_prevision_et_decision_de_routage_fr.md).
- **Reprise après panne.** Une chronologie distingue l’avis de panne, l’activation du secours et l’arrivée du premier paquet. *Réseaux*, p. 476, avec un renvoi depuis la p. 117. [Lire la fiche](panne_basculement_et_reprise_du_service_fr.md).
- **Capacité partagée.** Deux chemins qui empruntent un même lien doivent partager son débit disponible. *Réseaux*, p. 477, avec des renvois depuis les p. 99 et 170. [Lire la fiche](capacite_partagee_et_admission_des_flux_fr.md).
- **Couverture et erreur d’une prévision.** La couverture porte sur toutes les cibles et l’erreur compare les méthodes sur les mêmes cas. *Réseaux*, p. 478, avec un renvoi depuis la p. 359. [Lire la fiche](couverture_et_erreur_d_une_prevision_fr.md).

[Travaux pratiques, notebooks et code source](../README.md) · [Empreintes SHA-256 des PDF](les_grandes_idees_des_reseaux_publication_fr.json).

© Jean-Pierre Morard. Les livres sont diffusés sous [licence Creative Commons CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.fr), selon les mentions présentes dans chaque PDF. Les ressources citées conservent leurs propres licences.
