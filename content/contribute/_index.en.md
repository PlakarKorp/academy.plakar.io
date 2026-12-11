---
title: "Contribute"
summary: "Courses are plain Markdown in a public repository. Fixes, lessons and translations arrive as pull requests."
---

## Fix or improve a lesson

Every lesson has an **Edit this page** link. It opens the lesson's Markdown file on GitHub; propose your change and open a pull request. CI checks links, structure and front matter before anyone reviews it.

## How a course is organised

```
content/courses/<course>/
  _index.en.md              course card: title, current version
  v1/
    _index.en.md            version metadata: level, duration, objectives, skills
    01-first-store/
      index.en.md           lesson
      exercises/e1.en.md    one file per exercise
```

Front matter is validated against a schema, so a new course needs no code change. The repository's `CONTRIBUTING.md` documents every field.

## Translating

Translations sit next to the English file, with the language in the name: `index.fr.md` beside `index.en.md`. Each translation records which English version it was made from, so outdated translations are flagged automatically. Untranslated pages are shown in English with a notice.

Interface strings are in `i18n/<language>.yaml`, translated separately from course text.

## Instructor solutions

Worked solutions are not in the public repository. Educator Program members can contribute to them separately.
