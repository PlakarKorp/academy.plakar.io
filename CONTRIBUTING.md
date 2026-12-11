# Contributing to Plakar Academy

Open a pull request against `main`. Run `npm run check` first; CI runs it too.

## Course structure

```
content/courses/<course-id>/
  _index.en.md                 course card
  v1/
    _index.en.md               version metadata and course introduction
    01-<slug>/
      index.en.md              lesson
      exercises/e1.en.md       one file per exercise
    reference/index.en.md      optional reference page (kind: reference)
```

A course id never changes. A published version directory is frozen: typo and
clarity fixes bump the patch number in place; anything that changes an
exercise, its numbering or the tested Plakar range goes into a new `v2/`.

## Front matter

The schema is enforced in `layouts/_partials/validate.html`; a violation stops
the build and names the file.

Course card: `title`, `layout: course`, `current` (version directory), `summary`.

Version: `title`, `layout: course-version`, `summary`, `level`
(`beginner` | `intermediate` | `advanced`), `duration_hours`, `prerequisites`,
`objectives`, `skills`, `plakar` (tested range), `teacher_resources`,
`certificate` (`none` | `completion`), `version` (`MAJOR.MINOR.PATCH`),
`status` (`draft` | `published` | `retired`).

Lesson: `title`, `layout: lesson`, `weight` (1, 2, 3… with no gaps), `summary`,
`duration_minutes`, `lab` (`none` | `container` | `vm`), `concepts`,
`objectives`, `why`, `expected_outcome`, `check` (list of `q`, `options`,
`answer` as a zero-based index, `explain`), `troubleshoot` (list).

Exercise: `id` (`e1`, `e2`… matching the file), `weight`, `level` (1 to 3),
`gradable` (`auto` | `rubric` | `none`).

## Translating

Put the translation next to the English file with the language code:
`index.fr.md` beside `index.en.md`. Add `source_hash` with the sha256 of the
English file you translated (`sha256sum index.en.md`). When the English file
changes, the translation is reported as outdated in
`.build/translation-status.json`.

Interface strings live in `i18n/<lang>.yaml`.

## Instructor solutions

Worked solutions use the exercise ids (`v1/05-integrity/e2`) and live in the
private `academy-instructor` repository. Never add a solution to this
repository: everything here is published.

## Curriculum mappings

`data/curriculum.yaml` lists countries and qualifications with
`status: not-mapped`. A mapping becomes `verified` only with an official
reference, a reviewer who teaches the qualification, and a date.
