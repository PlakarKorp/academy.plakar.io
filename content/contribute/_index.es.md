---
source_hash: "b59c53380736dac7f736919e8cb54a0ca411b0cfbc6510a5497675bfd353223f"
title: "Contribuir"
summary: "Los cursos son Markdown sencillo en un repositorio público. Las correcciones, lecciones y traducciones llegan como pull requests."
---

## Corregir o mejorar una lección

Cada lección tiene un enlace **Editar esta página**. Abre el archivo Markdown de la lección en GitHub; propón tu cambio y abre un pull request. La CI comprueba los enlaces, la estructura y el front matter antes de que nadie lo revise.

## Cómo se organiza un curso

```
content/courses/<course>/
  _index.en.md              course card: title, current version
  v1/
    _index.en.md            version metadata: level, duration, objectives, skills
    01-first-store/
      index.en.md           lesson
      exercises/e1.en.md    one file per exercise
```

El front matter se valida contra un esquema, así que un curso nuevo no requiere ningún cambio de código. El archivo `CONTRIBUTING.md` del repositorio documenta cada campo.

## Traducir {#translating}

Las traducciones se colocan junto al archivo en inglés, con el idioma en el nombre: `index.fr.md` al lado de `index.en.md`. Cada traducción registra a partir de qué versión en inglés se hizo, de modo que las traducciones desactualizadas se señalan automáticamente. Las páginas sin traducir se muestran en inglés con un aviso.

Los textos de la interfaz están en `i18n/<language>.yaml` y se traducen aparte del texto de los cursos.

## Soluciones para el profesorado

Las soluciones detalladas no están en el repositorio público. Los miembros del Programa para docentes pueden contribuir a ellas por separado.
