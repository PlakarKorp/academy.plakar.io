# academy.plakar.io

Plakar Academy: free, hands-on courses on backup, disaster recovery and data
resilience, with ready-to-teach materials for educators.

A static Hugo site. Courses are Markdown with validated front matter; the
design is vendored from plakar.io (plakarium tokens, fonts, icons, Nestor).

## Quickstart

```sh
npm install
npm run dev        # http://localhost:1313/en/
```

Requires Hugo extended at the version in `.hugo-version`, Node.js (see
`.node-version`) and Python 3.

## Commands

| Command          | What it does                                                         |
| ---------------- | -------------------------------------------------------------------- |
| `npm run dev`    | Write English stand-ins for untranslated pages, then `hugo server`   |
| `npm run build`  | Production build into `public/`                                      |
| `npm run check`  | Validate content (inside the Hugo build), build, check internal links |
| `npm run format` | Format with Prettier                                                 |

## Layout

| Path                          | Contents                                                    |
| ----------------------------- | ----------------------------------------------------------- |
| `content/courses/<course>/`   | Course card; one directory per course version (`v1/`)       |
| `content/teach/<course>/<v>/` | Teaching guide for a course version                         |
| `content/<page>/`             | Audience and information pages                              |
| `i18n/`                       | Interface strings, one file per language                    |
| `layouts/`                    | Templates; `_partials/validate.html` holds the content schema |
| `assets/`                     | CSS (tokens vendored from plakar.io), JS, icons, images     |
| `scripts/`                    | Fallback generator, link checker, one-off course import     |

Instructor solutions are **not** in this repository. See `CONTRIBUTING.md`.

## Publishing

Every push to `main` builds the site and commits the output to the
`gh-pages` branch (`.github/workflows/publish-site.yml`), as plakar.io does.
Pull `gh-pages` to get the built site; `static/CNAME` sets the custom domain.

A `vX.Y.Z-rc.N` tag also builds an image (`.github/workflows/publish-image.yml`),
which https://academy.stg.plakar.io/ picks up by itself.

## Languages

`en`, `fr`, `es`. Every URL carries its language prefix. A page with
no translation is built from the English file, marked `fallback: true`: it
shows a notice, is `noindex`, points its canonical link at the English page,
and is left out of hreflang and the sitemap.

## Licences

Course content: CC BY 4.0 (`LICENSE-CONTENT.md`). Code: ISC (`LICENSE`).
Plakar, its logo, Nestor and Chunky are trademarks of PlakarKorp and are not
covered by either licence.
