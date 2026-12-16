---
aliases: ["/courses/protect-data-with-plakar/v1/04-label-find-exclude/"]
source_hash: "0695d2929fe9cd017e8c2f6ac02c27bd3ee29f79097f0e703b2b9a3cae2af0db"
title: "Etiquetar, buscar, comparar, excluir"
layout: "lesson"
weight: 5
summary: "Asigna a las instantáneas metadatos que puedas consultar más tarde, busca archivos a lo largo del historial, compara instantáneas y deja fuera lo que no sirve."
duration_minutes: 40
lab: "container"
concepts: ["metadata", "selection", "exclusion"]
objectives: ["Asociar metadatos a las instantáneas y consultarlos", "Buscar archivos a lo largo del historial y comparar instantáneas", "Excluir archivos de forma segura y verificar las reglas"]
why: "Durante un incidente, encontrar rápido la instantánea correcta forma parte del tiempo de recuperación. Metadatos como el trabajo (job) o la etiqueta (tag) también determinan más adelante la retención. Las exclusiones dejan fuera las cachés y los archivos temporales, pero una regla errónea elimina en silencio datos de todas las copias de seguridad futuras, así que las reglas se comprueban siempre antes de usarlas."
expected_outcome: "`ls -tag daily` muestra exactamente las instantáneas diarias, y una ejecución de prueba con tu archivo de exclusiones no lista ninguna entrada `tmp/` ni ningún archivo `.bin`."
check: [{"q": "¿Qué selecciona `-days 7 -per-day 1`?", "options": ["Todo lo de los últimos 7 días más una por día para siempre", "Como máximo una instantánea por día durante los últimos 7 días", "Exactamente siete instantáneas", "Solo la instantánea más reciente"], "answer": 1, "explain": "Dentro de una misma unidad de tiempo, la ventana y el límite por intervalo forman una sola regla."}, {"q": "¿Cómo listas todas las instantáneas excepto las etiquetadas `daily`?", "options": ["`ls -tag -daily`", "`ls -tag '!daily'`", "`ls -exclude daily`", "`ls -not daily`"], "answer": 1, "explain": "Un prefijo `!` niega una etiqueta. Ponlo entre comillas para que tu shell no lo toque."}, {"q": "¿Por qué ejecutar `backup -dry-run` después de cambiar las reglas de exclusión?", "options": ["Hace que la siguiente copia de seguridad sea más rápida", "Una regla errónea elimina en silencio datos de todas las instantáneas futuras", "Plakar lo exige", "Limpia la caché"], "answer": 1, "explain": "Nada te avisa de los datos que has excluido. La ejecución de prueba es el único lugar donde los ves."}]
troubleshoot: ["`locate` no encuentra nada: pon el patrón entre comillas; si no, tu shell lo expande antes.", "Una regla de exclusión no tiene efecto: las reglas usan la sintaxis de gitignore; los directorios necesitan una barra final."]
---

## Metadatos de las instantáneas

`backup` acepta etiquetas que se guardan en la instantánea y sirven como filtros en todas partes:

```sh
$ plakar at $S backup -tag lab,daily -name docs -job nightly ~/plakar-lab/data/docs
$ plakar at $S ls -tags
```

| Opción | Uso típico |
| --- | --- |
| `-tag a,b` | Etiquetas libres; también se pueden definir con `PLAKAR_TAGS` |
| `-name` | Qué se copió (`docs`, `postgres-main`) |
| `-job` | Qué trabajo programado la generó |
| `-category`, `-environment`, `-perimeter` | Clasificación: por ejemplo `db`, `prod`, `eu-west` |

## Opciones de consulta

`ls`, `check`, `locate`, `mount`, `sync` y `prune` comparten las mismas opciones de selección (`plakar help query`); `rm` solo acepta los filtros. Los selectores eligen, los filtros acotan:

| Tipo | Opciones | Cómo se combinan |
| --- | --- | --- |
| Reglas de tiempo, una por unidad | `-days n` = los últimos n días; `-per-day m` = como máximo m por día. Lo mismo para minutos, horas, semanas, meses, años y días de la semana (`-mondays`, `-per-monday`…) | Dentro de una unidad, ambas se aplican juntas: `-days 7 -per-day 1` = una por día durante los últimos 7 días. Las reglas de unidades distintas se suman (unión) |
| Filtros | `-tag`, `-name`, `-job`, `-category`, `-environment`, `-perimeter`, `-root`, `-since`, `-before`, `-latest` | Intersección |

Sin ninguna regla de tiempo, se seleccionan todas las instantáneas y después se filtran.

`-since` y `-before` aceptan fechas (`2026-12-01`) o duraciones legibles (`7d`, `2h30m`, `"a month"`). Añade el prefijo `!` a una etiqueta para excluirla: `-tag '!daily'`.

## Buscar y comparar

```sh
$ plakar at $S locate '*.go'                        # todas las coincidencias, en todas las instantáneas
$ plakar at $S locate -snapshot <id> 'note1*'
$ plakar at $S diff <id1> <id2>                     # directorios raíz
$ plakar at $S diff -highlight <id1>:$HOME/plakar-lab/data/docs/note1.md <id2>:$HOME/plakar-lab/data/docs/note1.md
```

Pon los patrones de `locate` entre comillas para que tu shell no los expanda.

## Excluir archivos

Las exclusiones usan la sintaxis de gitignore:

```sh
$ plakar at $S backup -ignore 'tmp/' -ignore '*.tmp' ~/plakar-lab/data
$ plakar at $S backup -ignore-file ~/plakar-lab/.plakarignore ~/plakar-lab/data
$ plakar at $S backup -dry-run -ignore-file ~/plakar-lab/.plakarignore ~/plakar-lab/data
```

`-dry-run` muestra lo que se incluiría y no escribe nada. Úsalo cada vez que cambies las reglas de exclusión.
