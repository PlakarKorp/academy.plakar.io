---
aliases: ["/courses/protect-data-with-plakar/v1/03-restore/"]
source_hash: "347665292450cc09746151873492f5c954441f2a532542e06d9fd2a11c9c376e"
title: "Recuperar los datos"
layout: "lesson"
weight: 4
summary: "Restaura una instantánea completa, un solo archivo, o simplemente lee un archivo, sin alterar los datos en uso. Una copia de seguridad que nunca has restaurado es una hipótesis."
duration_minutes: 40
lab: "container"
concepts: ["recovery-time-objective", "restore-drill"]
objectives: ["Restaurar una instantánea, un directorio o un solo archivo", "Exportar datos como un archivo comprimido", "Demostrar que una restauración es idéntica al original"]
why: "Nadie necesita copias de seguridad; todo el mundo necesita restauraciones. El tiempo que tarda una restauración es el objetivo de tiempo de recuperación (RTO), y una copia de seguridad que nunca se ha restaurado es una hipótesis. Los simulacros de restauración periódicos son la forma en que los equipos descubren, con antelación, que algo falta."
expected_outcome: "Una nota borrada se restaura idéntica byte a byte, y una restauración completa en `/tmp/drill` coincide con el árbol en uso según `diff -r`."
check: [{"q": "¿Por qué indicar siempre `-to` a `restore`?", "options": ["Es más rápido", "Sin esta opción, los archivos acaban en un directorio nuevo, allí donde estés", "Cifra la salida", "El comando lo exige"], "answer": 1, "explain": "Sin `-to`, `restore` crea un directorio `plakar-<date>` dentro del directorio actual: es fácil perderle la pista y es fácil llenar un disco con él."}, {"q": "Un compañero necesita algunos archivos como un único adjunto. ¿Qué comando usas?", "options": ["`plakar restore`", "`plakar archive -format zip`", "`plakar cat`", "`plakar sync`"], "answer": 1, "explain": "`archive` genera un tarball o un zip de cualquier ruta de una instantánea."}, {"q": "¿Cuándo ha tenido éxito un simulacro de restauración?", "options": ["Cuando `restore` termina con 0", "Cuando los archivos aparecen en el destino", "Cuando el árbol restaurado es idéntico al origen, por ejemplo cuando `diff -r` no muestra nada", "Cuando el almacén es más pequeño"], "answer": 2, "explain": "Solo una comparación demuestra que el contenido es correcto. Un código de salida solo dice que el comando se ejecutó."}]
troubleshoot: ["Quieres permisos predecibles en los archivos restaurados: añade `-skip-permissions`.", "`mount` falla: instala FUSE (`fuse3` en Linux, macFUSE en macOS), o explora con `plakar ui`.", "`ui` en una máquina remota: ejecútalo con `-addr localhost:9090 -no-spawn` y abre un túnel SSH hacia ese puerto."]
---

## Cinco formas de recuperar datos

| Necesidad | Comando |
| --- | --- |
| Una instantánea completa en un directorio | `plakar at $S restore -to /tmp/r <id>` |
| Un archivo o un subárbol | `plakar at $S restore -to /tmp/r <id>:$HOME/plakar-lab/data/docs` |
| Mostrar un archivo | `plakar at $S cat <id>:$HOME/plakar-lab/data/docs/note1.md` |
| Un tar / tar.gz / zip para entregar a alguien | `plakar at $S archive -format tarball -output docs.tar.gz <id>:$HOME/plakar-lab/data/docs` |
| Explorar en solo lectura | `plakar at $S mount -to ~/mnt` (FUSE) o `plakar at $S ui` (web) |

Indica siempre `-to`. Sin esta opción, `restore` escribe en un directorio nuevo `plakar-<date>` dentro del directorio actual, y sin un ID de instantánea restaura la última instantánea completa. Ambas cosas son fáciles de provocar por accidente; `-to` dice adónde van los datos.

`restore` escribe el contenido de la ruta elegida en el destino: `-to /tmp/r <id>:$HOME/plakar-lab/data/docs` deja las notas directamente en `/tmp/r`, y una instantánea completa queda como `/tmp/r/docs`, `/tmp/r/media`…

Extras útiles:

- `restore -skip-permissions` ignora los permisos guardados y usa valores por defecto (0750 para directorios, 0640 para archivos).
- `cat -highlight` añade resaltado de sintaxis; `cat -decompress` descomprime al vuelo los archivos `.gz`.
- `archive -rebase` elimina la ruta inicial para que el archivo comprimido empiece en el directorio seleccionado.
- `ui` abre la interfaz web en tu navegador, en localhost, con un token de acceso. Usa `-addr localhost:9090 -no-spawn` en una máquina sin pantalla y redirige el puerto por un túnel SSH. No uses `-no-auth` ni `-cors` en nada que sea accesible desde una red.
- `mount` necesita FUSE (`fuse3` en Linux, macFUSE en macOS). Desmonta con `umount ~/mnt` (`fusermount -u` en algunas configuraciones de Linux).
