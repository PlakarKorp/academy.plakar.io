---
aliases: ["/teach/protect-data-with-plakar/v1/"]
source_hash: "5855fdeee06981dd05c6923bb52f2c12be8fa49e04fae7ba4be10556f072d5e1"
title: "Guide de l'enseignant : Les fondamentaux de la sauvegarde et de la restauration"
layout: "teaching-guide"
course: "/courses/backup-and-recovery-fundamentals-with-plakar"
version: "v1"
summary: "Plans de séance, durées, préparation de la salle et repères d'évaluation pour la version 1 du cours."
---

## Préparation de la salle

- **Machines.** Une machine Linux ou macOS par étudiant, ou une machine virtuelle Linux. Les étudiants sous Windows peuvent utiliser WSL 2. Les leçons 10 et 11 nécessitent systemd et SSH, ce qui est le plus simple dans une machine virtuelle Linux.
- **Logiciel.** Plakar v1.1.8 ou ultérieure dans la série v1.1, installé avant la première séance. La leçon 2 liste les commandes d'installation par plateforme.
- **Réseau.** Les leçons 1 à 10 fonctionnent sans Internet une fois Plakar installé. La leçon 11 installe un paquet d'intégration depuis le serveur de paquets Plakar, ce qui nécessite Internet et un compte gratuit, ou un paquet préparé à l'avance.
- **Disque.** Environ 200 Mo libres par étudiant pour le répertoire de TP et les dépôts.
- **Données.** Les étudiants n'utilisent jamais que le répertoire de TP créé dans la leçon 2. Rappelez-leur de ne pas lancer les commandes sur de vraies données.

## Planning suggéré

Le cours tient en six séances de 90 minutes, plus le projet final comme projet noté :

| Séance | Leçons |
| --- | --- |
| 1 | 1 et 2 |
| 2 | 3 et 4 |
| 3 | 5 et 6 |
| 4 | 7 et 8 |
| 5 | 9 et 10 |
| 6 | 11, puis lancement du projet final |
| Projet | Projet final, 1 à 2 semaines, noté |

## Consignes d'évaluation

Les exercices sont formatifs. Les étudiants peuvent vérifier eux-mêmes leur travail à l'aide du résultat attendu et de la vérification des connaissances de chaque leçon.

Pour l'évaluation sommative, utilisez le projet final. Notez-le sur les éléments que l'étudiant produit : sa procédure d'exploitation (runbook), ses dépôts, et une courte présentation orale de son exercice de reprise. Critères suggérés :

| Critère | Ce qu'il faut regarder |
| --- | --- |
| Exactitude | Les dépôts, sources, planification et politiques fonctionnent comme demandé ; `check` passe sur les deux dépôts |
| Preuves | L'exercice de reprise est documenté avec les commandes, les sommes de contrôle avant et après, et les temps mesurés |
| Compréhension | L'étudiant sait expliquer la règle 3-2-1, le RPO et le RTO, et pourquoi chaque choix de sa configuration a été fait |
| Gestion des clés | Aucune phrase secrète dans l'historique du shell, les fichiers d'unité ou la configuration versionnée |
| Sécurité | Les politiques de rétention ont été testées à blanc avant d'être appliquées ; aucune donnée réelle n'a été mise en danger |

Des grilles module par module et un correcteur automatique pour les exercices vérifiables sont en préparation.

## Ressources pour l'enseignant

Les corrigés de chaque exercice et la configuration de référence du projet final sont mis à la disposition des enseignants via le [programme enseignants](../../../educators/). Ils ne sont pas publiés sur ce site.

## Impression

Chaque leçon s'imprime proprement depuis le navigateur : la navigation et les boutons sont masqués, et les exercices et vérifications des connaissances sont conservés.
