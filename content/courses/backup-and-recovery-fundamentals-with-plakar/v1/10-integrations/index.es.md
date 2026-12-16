---
aliases: ["/courses/protect-data-with-plakar/v1/10-integrations/"]
source_hash: "02ce92a1ee10862229cd0a69e005b468396b427723eff1cdc832d77137711cd8"
title: "Integraciones"
layout: "lesson"
weight: 11
summary: "Instala conectores para que Plakar pueda almacenar en algo más que el sistema de archivos local, hacer copias de seguridad desde ello y restaurar en ello."
duration_minutes: 40
lab: "vm"
concepts: ["connectors", "least-privilege"]
objectives: ["Instalar paquetes de integración", "Usar un almacén remoto y un origen remoto", "Planificar la protección de un sistema que administras"]
why: "La mayoría de los datos no están en un portátil: están en buckets, bases de datos y herramientas SaaS. Un plan de protección cubre esos orígenes y guarda una copia en otro lugar. Los conectores contienen credenciales, así que cada uno recibe solo el acceso que necesita."
expected_outcome: "El paquete `sftp` está instalado y un almacén SFTP en loopback contiene una copia sincronizada del almacén del laboratorio."
check: [{"q": "¿Qué tres tipos de conectores puede proporcionar una integración?", "options": ["Entrada, salida, caché", "Almacenamiento, conector de importación, conector de exportación", "Cliente, servidor, proxy", "Lectura, escritura, borrado"], "answer": 1, "explain": "El almacenamiento aloja un almacén, un conector de importación es un origen de copia de seguridad y un conector de exportación, un destino de restauración."}, {"q": "¿Qué conectores incluye Plakar v1.1.8 sin instalar ningún paquete?", "options": ["s3 y sftp", "fs, http, ptar, tar y stdio", "Solo fs", "Todos"], "answer": 1, "explain": "Todo lo demás, S3 y SFTP incluidos, se instala con `plakar pkg add`."}, {"q": "¿Cómo pruebas las credenciales de un almacén nuevo antes de la primera ejecución real?", "options": ["Haciendo una copia de seguridad y viendo qué pasa", "`plakar store ping <name>`", "`plakar check`", "`plakar login`"], "answer": 1, "explain": "`ping` comprueba la conectividad y las credenciales sin escribir nada."}]
troubleshoot: ["`pkg add` te pide que inicies sesión: ejecuta `plakar login`, o compila el paquete localmente con `plakar pkg build ./<recipe>.yaml`.", "Falla la autenticación SFTP: asegúrate primero de que `ssh` al mismo equipo funciona con tu clave."]
---

Cada integración proporciona hasta tres conectores: un **almacenamiento** (donde reside un almacén Kloset), un **conector de importación** (un origen de copia de seguridad) y un **conector de exportación** (un destino de restauración). Una vez instalados, se usan con los mismos comandos `store`, `source` y `destination` del Módulo 7.

| Familia | Ejemplos |
| --- | --- |
| Almacenamiento y nube | s3, sftp, gcs, azblob, webdav, smb, nfs, dropbox, googledrive, onedrive, rclone |
| Infraestructura | proxmox, kubernetes, etcd, vmware, vault |
| Bases de datos | postgres, mysql, mongodb, mssql, sqlite |
| Otros | imap, notion, ldap, vss |

El catálogo completo y las opciones de cada conector están en plakar.io/docs → Integrations.

## Instalar paquetes

Los paquetes precompilados vienen del servidor de paquetes de Plakar, que requiere un inicio de sesión gratuito:

```sh
$ plakar login                  # OAuth de GitHub en el navegador (por defecto)
$ plakar login -email you@example.com
$ plakar pkg add sftp           # la última; sftp@<version> fija una
$ plakar pkg show               # paquetes instalados
$ plakar pkg add -u             # actualiza todos los paquetes instalados
$ plakar pkg rm sftp
```

Si no quieres iniciar sesión: `plakar pkg build ./<recipe>.yaml` descarga las fuentes indicadas en la receta de la integración (consulta `plakar-pkg-recipe.yaml(5)`) y compila el paquete en el directorio actual (necesita `git`, `make` y una cadena de herramientas de Go). Se comprueba la firma de los paquetes y tu propia compilación no está firmada, así que instálala con `plakar pkg add -allow-unsigned ./<file>.ptar`. Usa `-allow-unsigned` solo para tus propias compilaciones.

## Usar uno

```sh
$ plakar store add nas sftp://backup@nas.local/srv/plakar passphrase_cmd="pass show plakar/nas"
$ plakar at @nas create
$ plakar at @lab sync to @nas

$ plakar source add web sftp://deploy@web1/var/www
$ plakar at @lab backup -tag web @web
```

Usa `plakar source ping web` o `plakar store ping nas` para probar la conectividad y las credenciales antes de la primera ejecución real.
