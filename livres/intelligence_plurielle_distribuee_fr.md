# Étude de synthèse : intelligence plurielle, distribuée et gouvernée

Cette étude prolonge le chapitre 12 du [volume agents IA](de_la_prediction_a_l_autonomie_fr.md). Elle propose une architecture conceptuelle agrégeant Tokki (Token Killer), AGILAB et le RIP (Réseau d’Infrastructure Privé), administré par PiaOps (Plateforme IA opérationnelle). Elle ne décrit pas une intégration déjà opérationnelle. La présentation est volontairement générique : aucune topologie privée, adresse, configuration sensible ou procédure d'administration interne n'est publiée.

## Trois niveaux d'orchestration

| Niveau | Système | Fonction |
|---|---|---|
| Cognitif et agentique | Tokki | Objectifs, contexte, choix des modèles et outils, décisions |
| Algorithmique et computationnel | AGILAB | Applications, données, parallélisme et allocation du calcul |
| Infrastructurel | RIP / PiaOps | Configuration des ressources, services, sécurité et continuité |

~~~mermaid
flowchart TD
    U[Objectifs et contraintes] <--> T
    subgraph T[Tokki — couche agentique]
      O[Orchestration cognitive]
      L[LLM]
      C[Contexte]
      R[Routage]
      E[Environnement]
      X[Exécution]
      A[Auto-amélioration]
      O <--> L
      O <--> C
      O <--> R
      O <--> E
      O <--> X
      O <--> A
    end
    subgraph G[AGILAB — couche computationnelle]
      D[Orchestration du calcul]
      M[Algorithmes et données]
      P[Parallélisme et optimisation]
      D <--> M
      D <--> P
    end
    subgraph B[RIP / PiaOps — couche infrastructurelle]
      I[Automatisation des opérations]
      S[Identité et confiance]
      V[Services et ressources]
      H[Supervision et résilience]
      I <--> S
      I <--> V
      I <--> H
    end
    X <-->|Tâches et résultats| D
    D <-->|Besoins et disponibilité| I
    E <-->|Observations autorisées| H
    V <--> F[Infrastructure physique et virtualisée]
~~~

## Dimensions transversales

La sécurité, la confiance, la supervision et la résilience traversent les trois niveaux. La documentation de PiaOps décrit une administration automatisée par catalogue d'opérations, des services d'identité et de confiance, des diagnostics et des mécanismes de sauvegarde et restauration. Elle distingue les opérations autorisées des opérations nécessitant un administrateur qualifié. Ces mécanismes sont principalement programmés ; leur existence ne démontre pas une intelligence adaptative. Une politique d'autorisation doit être appliquée hors du LLM, indépendamment de ses déclarations.

## Boucle d'autonomie

Observer → comprendre → décider → calculer et agir → vérifier → adapter. L'adaptation peut modifier le contexte, une stratégie ou une configuration autorisée ; elle ne signifie pas automatiquement une mise à jour des poids. Les résultats des calculs et les observations infrastructurelles peuvent alimenter une évaluation indépendante.

## Formalisation et évaluation

Une politique de mission choisit des tâches ; un ordonnanceur choisit des ressources de calcul ; une politique d'exploitation détermine les opérations infrastructurelles admissibles. Optimiser conjointement le succès vérifié sous contraintes de coût, latence, disponibilité et autorisations. Les interdictions de sécurité ne sont pas des pénalités échangeables contre un meilleur score.

Comparer les configurations sur les mêmes missions et ressources, en mesurant réussite, coût, latence, disponibilité, récupération et violations. Injecter des pannes uniquement dans un environnement isolé. Le [protocole factoriel modèle-orchestrateur](autonomie_apprise_programmee_fr.md) peut être étendu à un troisième facteur infrastructurel, sans confondre amélioration du modèle et amélioration de la disponibilité des outils.

## Portée

L'intelligence globale résulte de la coopération de mécanismes hétérogènes, appris ou programmés. La partie RIP s'appuie sur une consultation de sa documentation privée, sans reproduction de détails internes. Les interfaces entre les trois systèmes et le code local de Tokki n'ont pas été audités ; les flèches représentent des interfaces proposées, non des connexions vérifiées. Aucun résultat expérimental ni déploiement intégré n'est revendiqué.
