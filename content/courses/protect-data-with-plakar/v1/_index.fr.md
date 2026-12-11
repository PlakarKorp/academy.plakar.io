---
source_hash: "708ac0a2ad806867aecfc6b984a6136ceba98479240785959b855dc070eeb72e"
title: "Protéger ses données avec Plakar"
layout: "course-version"
summary: "Sauvegarde, restauration, intégrité, rétention et planification, pratiquées de bout en bout sur votre propre machine."
level: "beginner"
duration_hours: 8
prerequisites: ["À l'aise avec un shell Unix : fichiers, répertoires, variables d'environnement"]
objectives: ["Expliquer la règle 3-2-1, le RPO et le RTO, et les appliquer avec des dépôts indépendants", "Sauvegarder, restaurer et prouver qu'une restauration est identique à la source", "Détecter une corruption et expliquer pourquoi des copies indépendantes sont importantes", "Protéger les clés de chiffrement sans les exposer", "Écrire, prévisualiser et appliquer une politique de rétention", "Planifier des sauvegardes vérifiées et rendre les échecs visibles"]
skills: ["Sauvegarde", "Restauration et exercices de restauration", "Vérification d'intégrité", "Gestion des clés", "Réplication hors site", "Politiques de rétention", "Planification et supervision"]
plakar: ">=1.1.8 <1.2"
teacher_resources: true
certificate: "none"
version: "1.0.0"
status: "published"
---

Dix modules et un projet final vous mènent de l'installation de Plakar à des sauvegardes planifiées, vérifiées et en plusieurs copies, avec une politique de rétention. Chaque module se compose d'une courte explication, d'une démonstration guidée, puis d'exercices. Les enseignants reçoivent les corrigés via le programme enseignants.

**Public.** À l'aise avec un shell Unix. Aucune connaissance préalable de Plakar ni d'un outil de sauvegarde n'est requise.

**Version.** Plakar Community v1.1.8 (la version stable actuelle). Les commandes et les options suivent les pages de manuel de la v1.1.8 ; lancez `plakar help <command>` pour les vérifier sur votre installation.

**Durée.** Environ 6 h 30 pour les dix modules (30 à 50 minutes chacun), plus 1 à 2 heures pour le projet final.

## Conventions

- Les lignes `$` sont les commandes que vous tapez. Les lignes sans `$` sont une sortie ou le contenu d'un fichier.
- `<id>` désigne un identifiant d'instantané affiché par `plakar ls`. Un court préfixe suffit.
- Les exercices sont gradués : ★ pratique directe, ★★ combinaison de commandes, ★★★ réflexion.
