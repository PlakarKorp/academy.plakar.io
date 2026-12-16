---
aliases: ["/courses/protect-data-with-plakar/v1/08-retention/"]
source_hash: "870a38179d7958eb35f356150fc511664986a2228fca94920ce7676e1eb04940"
title: "Retención: eliminar, depurar, recuperar espacio"
layout: "lesson"
weight: 9
summary: "Elimina instantáneas de forma segura, a mano o mediante una política, y libera de verdad el espacio."
duration_minutes: 40
lab: "container"
concepts: ["retention-policy", "data-minimisation"]
objectives: ["Eliminar instantáneas de forma segura", "Escribir y aplicar una política de retención", "Recuperar espacio de almacenamiento"]
why: "Conservarlo todo para siempre cuesta dinero y puede infringir la ley: los datos personales suelen tener un periodo máximo de conservación. Conservar demasiado poco te deja sin la versión que necesitas. Una política de retención es ese equilibrio puesto por escrito y, como la eliminación no se puede deshacer, siempre se previsualiza antes."
expected_outcome: "El plan de la simulación coincide con tu política y, después de `-apply` y `maintenance`, solo quedan las instantáneas conservadas."
check: [{"q": "Después de `rm -apply`, ¿cuándo se libera realmente el espacio en disco?", "options": ["Inmediatamente", "Cuando se ejecuta `maintenance`", "En la siguiente copia de seguridad", "Nunca"], "answer": 1, "explain": "`rm` y `prune` eliminan instantáneas; `maintenance` recupera los fragmentos que ya no usa ninguna instantánea, tras un periodo de gracia."}, {"q": "¿Qué describe una política de retención?", "options": ["Qué eliminar", "Qué conservar", "Cuándo hacer la copia de seguridad", "Dónde almacenar"], "answer": 1, "explain": "La política selecciona las instantáneas que se conservan; `prune` elimina el resto."}, {"q": "Depuras el almacén principal y después ejecutas `sync with` con el secundario. ¿Qué ocurre?", "options": ["Se depuran los dos", "Las instantáneas depuradas vuelven desde el secundario", "Nada", "Se elimina el secundario"], "answer": 1, "explain": "`sync with` copia las instantáneas que faltan en ambos sentidos. Usa `sync to`, en un solo sentido, y depura cada almacén por separado."}]
troubleshoot: ["`prune` no elimina nada: sin `-apply` solo muestra el plan.", "Todas las instantáneas `hist` tienen la fecha de hoy: la marca de tiempo estaba vacía. Comprueba que el comando `date` del bucle muestra una fecha.", "`maintenance` libera poco: otras instantáneas siguen usando los fragmentos."]
---

Eliminar tiene dos pasos. `rm` o `prune` eliminan instantáneas; los fragmentos a los que hacían referencia permanecen hasta que `maintenance` detecta que ya nadie los referencia y los recupera. Tanto `rm` como `prune` son simulaciones salvo que pases `-apply`.

## A mano: rm

```sh
$ plakar at @lab rm <id>                        # muestra lo que se eliminaría
$ plakar at @lab rm -apply <id>                 # lo elimina
$ plakar at @lab rm -before 30d -tag daily      # las opciones de consulta seleccionan qué se elimina
```

## Mediante una política: prune

Una política describe lo que se **conserva**; `prune` elimina todo lo demás e indica por qué se conserva o se elimina cada instantánea.

```sh
$ plakar policy add weekly
$ plakar policy set weekly weeks=12 per-week=1    # una por semana, últimas 12 semanas
$ plakar policy show weekly
$ plakar at @lab prune -policy weekly           # simulación: "would keep N and delete M"
$ plakar at @lab prune -policy weekly -apply
```

Las opciones de una política son las reglas de tiempo del Módulo 5 sin el guion. Una regla sin límite conserva todas las instantáneas de su ventana: `days=7` conserva todo lo de los últimos siete días. No pongas `since` ni `before` en una política: son filtros, se guardan como una fecha fija al ejecutar `policy set`, y las instantáneas que quedan fuera nunca se consideran para eliminarlas. Las opciones de la línea de comandos sobrescriben la política durante una ejecución, por ejemplo `prune -policy weekly -tag daily`. Usa `-group-by name` (o `job`, `tag`, `root`…) para aplicar las reglas por separado a cada conjunto de copias de seguridad de un almacén compartido.

## Recuperar espacio

```sh
$ plakar at @lab maintenance
```

`maintenance` marca los datos que ninguna instantánea usa y los borra en una ejecución posterior, tras un periodo de gracia de 7 días, así que el espacio no se libera de inmediato. Ejecútalo después de depurar, no después de cada copia de seguridad. Cada almacén se depura y se mantiene por separado: depurar `lab` no afecta a `lab2`.
