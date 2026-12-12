---
aliases: ["/courses/protect-data-with-plakar/v1/06-names-and-secrets/"]
source_hash: "3a4e04702fe74f84a806cd5e2eb5729b4041ed1ef6e6eeff11151d54164ca6fc"
title: "Almacenes, orígenes y frases de contraseña con nombre"
layout: "lesson"
weight: 6
summary: "Sustituye rutas y una frase de contraseña exportada por nombres cortos del tipo `@names`, y saca la frase de contraseña del entorno de tu shell."
duration_minutes: 40
lab: "container"
concepts: ["secrets-management", "configuration"]
objectives: ["Dar nombre a almacenes, orígenes y destinos", "Proporcionar la frase de contraseña sin exponerla", "Compartir la configuración sin compartir los secretos"]
why: "Un almacén cifrado traslada el problema a la clave. Una frase de contraseña escrita en una variable de entorno acaba en el historial del shell y en los procesos hijos; si se pierde para siempre, se lleva los datos con ella. Las instalaciones reales obtienen la clave de un gestor de secretos en el momento de la ejecución, y ese gestor de secretos tiene su propia copia de seguridad."
expected_outcome: "`plakar at @lab ls` se ejecuta con `PLAKAR_PASSPHRASE` sin definir y sin pedir nada."
check: [{"q": "¿Qué fuente de la frase de contraseña tiene prioridad cuando hay varias definidas?", "options": ["`PLAKAR_PASSPHRASE`", "La opción `-keyfile`", "La solicitud interactiva", "`passphrase_cmd`"], "answer": 1, "explain": "Primero va un archivo de clave pasado en la línea de comandos, después la configuración del almacén y después el entorno."}, {"q": "¿Dónde se guardan los almacenes con nombre?", "options": ["Dentro del almacén", "`~/.config/plakar/stores.yml`", "`/etc/plakar.conf`", "En el historial del shell"], "answer": 1, "explain": "Los almacenes, los orígenes y los destinos tienen cada uno su propio archivo YAML en `~/.config/plakar/`."}, {"q": "¿Qué te aporta `passphrase_cmd` frente a `passphrase=`?", "options": ["Nada", "El secreto se obtiene en el momento de la ejecución y nunca se escribe en la configuración", "Un cifrado más fuerte", "Funciona sin frase de contraseña"], "answer": 1, "explain": "La configuración contiene un comando, no el secreto, así que se puede compartir y subir (commit) a un repositorio."}]
troubleshoot: ["`could not resolve repository: @lab`: el almacén no está definido. Compruébalo con `plakar store show`.", "Sigue pidiendo la frase de contraseña: ejecuta el comando de `passphrase_cmd` por separado y comprueba que solo imprime la frase de contraseña."]
---

Tres comandos gestionan configuraciones con nombre, que se guardan en `~/.config/plakar/`:

| Comando | Da nombre a… | Se usa como | Archivo |
| --- | --- | --- | --- |
| `plakar store` | un almacén Kloset | `plakar at @name …` | `stores.yml` |
| `plakar source` | un lugar del que hacer copia de seguridad | `backup @name` | `sources.yml` |
| `plakar destination` | un lugar al que restaurar | `restore -to @name …` | `destinations.yml` |

Los tres comparten los mismos subcomandos: `add`, `set`, `unset`, `show [-secrets]`, `check`, `ping`, `rm`, `import`.

## Dale nombre al almacén del laboratorio

```sh
$ plakar store add lab fs://$S
$ plakar store show
$ plakar at @lab ls
```

## Frases de contraseña, por orden de prioridad

| Método | Cómo | Contrapartida |
| --- | --- | --- |
| Archivo de clave | `plakar -keyfile ~/.config/plakar/lab.key at @lab …` | Explícito en cada comando |
| En la configuración del almacén | `plakar store set lab passphrase=…` | En texto plano en `stores.yml` |
| Desde un comando | `plakar store set lab passphrase_cmd='pass show plakar/lab'` | La obtiene de un gestor de secretos en el momento de la ejecución; recomendado |
| Entorno | `PLAKAR_PASSPHRASE` | Se filtra al historial del shell y a los procesos hijos |
| Solicitud interactiva | ninguno de los anteriores | Solo en modo interactivo |

`passphrase_cmd` ejecuta cualquier comando y lee la frase de contraseña de su salida: `pass`, `security find-generic-password -w` en macOS, `op read` para 1Password, o `cat` de un archivo con modo 600.

## Orígenes y destinos

```sh
$ plakar source add labdata fs://$HOME/plakar-lab/data
$ plakar at @lab backup @labdata                 # origen completo
$ plakar at @lab backup @labdata:docs            # relativa: se añade a la ruta del origen
$ plakar destination add drill fs:///tmp/drill
$ plakar at @lab restore -to @drill <id>
```

Para los conectores remotos, las opciones van en la configuración como `option=value` y se pueden sobrescribir en cada ejecución con `-o option=value`. `show` oculta los secretos salvo que pases `-secrets`.
