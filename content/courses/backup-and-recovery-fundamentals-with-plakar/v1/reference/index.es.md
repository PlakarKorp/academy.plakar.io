---
aliases: ["/courses/protect-data-with-plakar/v1/reference/"]
source_hash: "d1e1fcfc10d12e712d4460678aa6ea13662d4c2819e2f8287d0031a4835c884e"
title: "Hoja de referencia"
layout: "lesson"
weight: 99
kind: "reference"
summary: "Comandos, códigos de salida y variables de entorno en una sola página."
---

| Tarea | Comando |
| --- | --- |
| Crear un almacén | `plakar at <store> create` |
| Hacer una copia de seguridad | `plakar at @s backup [-check] [-tag t] [-ignore-file f] <path or @source>` |
| Listar instantáneas / contenido | `plakar at @s ls` · `plakar at @s ls -recursive <id>:/path` |
| Detalles de una instantánea y errores de lectura | `plakar at @s info <id>` · `info -errors <id>` |
| Restaurar | `plakar at @s restore -to <dir or @dest> <id>[:/path]` |
| Mostrar un archivo | `plakar at @s cat <id>:/path` |
| Exportar como tar.gz / zip | `plakar at @s archive -format tarball\|zip -output f <id>:/path` |
| Explorar | `plakar at @s ui` · `plakar at @s mount -to ~/mnt` |
| Buscar / comparar | `plakar at @s locate 'pattern'` · `plakar at @s diff <id1> <id2>` |
| Verificar | `plakar at @s check` · `check -fast -latest` |
| Copiar a otro almacén | `plakar at @s sync to @other` |
| Eliminar | `plakar at @s rm -apply <id>` |
| Aplicar la retención | `plakar at @s prune -policy p -apply` |
| Recuperar espacio | `plakar at @s maintenance` |
| Configuraciones con nombre | `plakar store\|source\|destination add\|set\|show\|ping\|rm …` |
| Políticas | `plakar policy add\|set\|show\|rm …` |
| Integraciones | `plakar login` · `plakar pkg add\|show\|rm <name>` |
| Archivo portátil (un solo archivo) | `plakar ptar -o f.ptar -k @s` · `plakar at ptar://f.ptar ls` |
| Servir un almacén | `plakar at @s server -listen host:port -token t` |
| Ayuda | `plakar help` · `plakar help <command>` · `plakar help query` |

## Códigos de salida

| Código | Significado |
| --- | --- |
| 0 | Éxito |
| 1 | Error general, incluido un archivo de clave ausente o un `passphrase_cmd` que falla |
| 2 | Opción no válida (se muestra la ayuda de uso) |
| 65 | Ha fallado la verificación de integridad de los datos |
| 66 | No se ha podido abrir o encontrar el almacén |
| 77 | Frase de contraseña incorrecta o almacén sin cifrar sin `PLAKAR_INSECURE_PLAINTEXT` |
| 78 | Versión de almacén incompatible |

## Entorno y archivos

| Nombre | Función |
| --- | --- |
| `PLAKAR_PASSPHRASE` | Frase de contraseña del almacén (la sustituyen `-keyfile` y la configuración del almacén) |
| `PLAKAR_REPOSITORY` | Almacén por defecto en lugar de `~/.plakar` |
| `PLAKAR_TAGS` | Etiquetas por defecto para `backup` |
| `PLAKAR_INSECURE_PLAINTEXT` | Habilita explícitamente los almacenes sin cifrar |
| `~/.config/plakar/{stores,sources,destinations}.yml` | Configuraciones con nombre |
| `~/.cache/plakar` | Caché local; se puede borrar sin riesgo, se reconstruye cuando hace falta |
