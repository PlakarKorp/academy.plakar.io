---
source_hash: "b59c53380736dac7f736919e8cb54a0ca411b0cfbc6510a5497675bfd353223f"
title: "Contribuer"
summary: "Les cours sont de simples fichiers Markdown dans un dépôt public. Corrections, leçons et traductions arrivent sous forme de pull requests."
---

## Corriger ou améliorer une leçon

Chaque leçon comporte un lien **Modifier cette page**. Il ouvre le fichier Markdown de la leçon sur GitHub ; proposez votre modification et ouvrez une pull request. La CI vérifie les liens, la structure et le front matter avant toute relecture.

## Organisation d'un cours

```
content/courses/<course>/
  _index.en.md              course card: title, current version
  v1/
    _index.en.md            version metadata: level, duration, objectives, skills
    01-first-store/
      index.en.md           lesson
      exercises/e1.en.md    one file per exercise
```

Le front matter est validé par un schéma : un nouveau cours ne demande donc aucune modification du code. Le fichier `CONTRIBUTING.md` du dépôt documente chaque champ.

## Traduire {#translating}

Les traductions se trouvent à côté du fichier anglais, avec la langue dans le nom : `index.fr.md` à côté de `index.en.md`. Chaque traduction enregistre la version anglaise dont elle est issue, ce qui permet de signaler automatiquement les traductions obsolètes. Les pages non traduites sont affichées en anglais avec un avertissement.

Les textes de l'interface se trouvent dans `i18n/<language>.yaml` et sont traduits séparément du texte des cours.

## Corrigés pour les enseignants

Les corrigés ne sont pas dans le dépôt public. Les membres du programme enseignants peuvent y contribuer séparément.
