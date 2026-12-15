---
aliases: ["/courses/protect-data-with-plakar/v1/02-first-backup/"]
source_hash: "34f673f8dc6ffc1d25fafd9383a4272bfd8d474fc447b07033c3e866c2e0a506"
title: "Tu primera copia de seguridad"
layout: "lesson"
weight: 2
summary: "Toma instantáneas, lístalas, explora su contenido y observa la deduplicación en acción."
duration_minutes: 30
lab: "container"
concepts: ["snapshot", "recovery-point-objective", "content-defined-chunking"]
objectives: ["Tomar, listar e inspeccionar instantáneas", "Medir la deduplicación en copias de seguridad repetidas", "Encontrar los archivos que una copia de seguridad no pudo leer"]
why: "Una instantánea es un punto en el tiempo al que puedes volver. La frecuencia con la que las tomas decide cuánto trabajo puedes perder: el objetivo de punto de recuperación (RPO). La deduplicación es lo que hace asequibles las instantáneas frecuentes, porque los datos sin cambios nunca se almacenan dos veces."
expected_outcome: "`plakar at $S ls` lista al menos tres instantáneas, y el almacén ha crecido mucho menos que tres veces el tamaño del conjunto de datos."
check: [{"q": "Haces una segunda copia de seguridad de un directorio sin cambios. ¿Qué añade el almacén?", "options": ["Una segunda copia completa", "Casi nada: solo los metadatos de la instantánea", "Media copia", "Nada en absoluto, la copia de seguridad se rechaza"], "answer": 1, "explain": "Todos los fragmentos ya están en el almacén, así que solo se escriben los metadatos que describen la nueva instantánea."}, {"q": "¿Dónde encuentras los archivos que no se pudieron leer durante una copia de seguridad?", "options": ["`plakar check`", "`plakar info -errors <id>`", "`plakar ls -recursive`", "En ningún sitio, la copia de seguridad falla"], "answer": 1, "explain": "La copia de seguridad se completa y registra lo que omitió. `info -errors` lista esos archivos."}, {"q": "Se inserta un byte al principio de un archivo de 20 MB. ¿Qué almacena la siguiente copia de seguridad?", "options": ["El archivo entero de nuevo", "Solo los fragmentos alrededor del cambio", "Nada", "Un archivo de diferencias"], "answer": 1, "explain": "Los límites de los fragmentos siguen al contenido, así que se realinean tras la inserción. Con bloques de tamaño fijo, todos se desplazarían."}]
troubleshoot: ["`ls <id>:path` no muestra nada: las rutas de una instantánea son absolutas. Usa `$HOME/...`, no `~/...` dentro de las comillas.", "Errores de permisos durante la copia de seguridad: revísalos con `info -errors` y ejecuta la copia de seguridad con un usuario que pueda leer los archivos."]
---

## Toma una instantánea

```sh
$ plakar at $S backup ~/plakar-lab/data
```

Sin ruta, `backup` toma una instantánea del directorio actual. Añade `-check` para verificar la instantánea justo después de escribirla; vale la pena en cualquier trabajo programado.

## Lista las instantáneas y su contenido

```sh
$ plakar at $S ls                                   # todas las instantáneas, IDs cortos
$ plakar at $S ls -uuid                             # IDs completos
$ plakar at $S ls <id>                              # nivel superior de una instantánea
$ plakar at $S ls -recursive <id>:$HOME/plakar-lab/data/docs
```

Las rutas dentro de una instantánea son las rutas absolutas de las que se hizo la copia de seguridad, así que `<id>:/path` siempre empieza en `/`.

## Inspecciona

```sh
$ plakar at $S info          # el almacén: configuración, cifrado, tamaños
$ plakar at $S info <id>     # una instantánea: metadatos, tamaño, recuentos
$ plakar at $S info -errors <id>   # archivos que no se pudieron leer durante la copia de seguridad
```

Una copia de seguridad que encontró archivos ilegibles se completa igualmente. `info -errors` es la forma de saber qué se omitió.
