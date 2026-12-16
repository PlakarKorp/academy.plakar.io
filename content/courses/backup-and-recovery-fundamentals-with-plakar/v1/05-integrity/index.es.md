---
aliases: ["/courses/protect-data-with-plakar/v1/05-integrity/"]
source_hash: "250ba45e42b44a1eef67d8185feb7dea57d6bb7cbf5ba87661840208f002ca5f"
title: "Verificar la integridad"
layout: "lesson"
weight: 6
summary: "Demuestra que el almacén está intacto y observa qué hace Plakar cuando no lo está."
duration_minutes: 30
lab: "container"
concepts: ["integrity", "bit-rot", "tamper-evidence"]
objectives: ["Verificar un almacén de forma completa y de forma rápida", "Reconocer cómo se informa de la corrupción", "Explicar por qué se necesitan copias independientes"]
why: "Los discos fallan sin avisar, los archivos se degradan y los atacantes manipulan. Sin verificación, el daño se descubre el día de la restauración, que es el peor día para enterarse. Plakar autentica cada fragmento, así que el daño es detectable; comprobar con regularidad convierte lo detectable en detectado."
expected_outcome: "Un `check` completo termina con 0 en el almacén del laboratorio y falla con un código distinto de cero en la copia dañada."
check: [{"q": "¿Qué omite `check -fast`?", "options": ["Nada, solo está optimizado", "La lectura y autenticación de los propios datos", "Los metadatos de la instantánea", "El cifrado"], "answer": 1, "explain": "`-fast` solo verifica la estructura. Un daño dentro de un fragmento de datos puede pasar desapercibido."}, {"q": "¿Qué código de salida indica datos corruptos?", "options": ["1", "65", "66", "77"], "answer": 1, "explain": "65 es un fallo de integridad de los datos. 77 es un problema de frase de contraseña o de clave, 66 un almacén que no se puede abrir."}, {"q": "¿Por qué un solo fragmento dañado puede afectar a varias instantáneas?", "options": ["Las instantáneas son copias unas de otras", "La deduplicación comparte fragmentos entre instantáneas", "Las comprobaciones son globales", "No puede"], "answer": 1, "explain": "Un fragmento almacenado una sola vez está referenciado por todas las instantáneas que lo contienen."}]
troubleshoot: ["Una comprobación completa tarda mucho: lee todos los datos almacenados. Usa `-fast` o `backup -check` a diario y una comprobación completa cada semana.", "La copia dañada sigue pasando la comprobación: los bytes que sobrescribiste cayeron en una parte del archivo que ninguna instantánea lee, como el relleno. Daña otro punto, por ejemplo la mitad del archivo."]
---

Cada fragmento lleva un MAC calculado con la clave del almacén, así que la manipulación o la degradación de bits es detectable, no silenciosa. `check` es la forma de preguntarlo.

```sh
$ plakar at $S check                         # todas las instantáneas, verificación completa de MAC
$ plakar at $S check <id>                    # una instantánea
$ plakar at $S check -fast -latest           # solo la estructura, sin MAC: comprobación rápida
$ plakar at $S check <id>:$HOME/plakar-lab/data/docs   # una ruta en una instantánea
$ plakar at $S backup -check ~/plakar-lab/data         # verificar justo después de escribir
```

`-fast` confirma que la estructura de la instantánea es coherente, pero no lee ni autentica los datos. Programa un `check` completo con regularidad, por ejemplo cada semana, y `-fast` o `backup -check` a diario.

El código de salida le dice a un script lo que ha ocurrido: 0 es limpio, 65 (`EX_DATAERR`) significa datos corruptos, 77 un problema de frase de contraseña o de clave, 66 un almacén que no se puede abrir.
