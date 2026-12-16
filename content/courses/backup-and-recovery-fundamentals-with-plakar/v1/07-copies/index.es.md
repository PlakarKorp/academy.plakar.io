---
aliases: ["/courses/protect-data-with-plakar/v1/07-copies/"]
source_hash: "e9d06e0b745589550378a169beb18544e608d7b1104301dcdda5960b74022a56"
title: "Más de una copia"
layout: "lesson"
weight: 8
summary: "Mantén copias independientes en almacenes separados, sirve un almacén por la red y empaqueta un almacén en un único archivo portátil."
duration_minutes: 50
lab: "container"
concepts: ["3-2-1-rule", "failure-domains", "ransomware-resilience"]
objectives: ["Mantener copias independientes en almacenes separados", "Servir un almacén por la red de forma segura", "Empaquetar un almacén en un archivo portátil"]
why: "Un almacén es un único dominio de fallo: un disco, un bucket, un conjunto de credenciales. El ransomware ataca todas las copias de seguridad que puede alcanzar. La regla 3-2-1 (tres copias, dos soportes, una externa) y las copias que un cliente no puede borrar son lo que sobrevive a un mal día."
expected_outcome: "Ambos almacenes muestran los mismos ID de instantánea, y una nota restaurada desde el archivo portátil coincide con la original."
check: [{"q": "¿Qué significa 3-2-1?", "options": ["3 copias de seguridad al día, 2 verificaciones, 1 restauración", "3 copias, 2 tipos de soporte, 1 externa", "3 almacenes, 2 claves, 1 administrador", "3 semanas, 2 meses, 1 año"], "answer": 1, "explain": "Tres copias de los datos, en dos tipos de soporte, con una de ellas externa."}, {"q": "Ejecutas `sync to` dos veces sin ninguna instantánea nueva entre medias. ¿Qué transfiere la segunda ejecución?", "options": ["Todo otra vez", "Nada", "Solo los metadatos", "La instantánea más reciente"], "answer": 1, "explain": "La sincronización copia lo que le falta al destino. Por eso es seguro programarla."}, {"q": "Un cliente usa un almacén a través de `plakar server` iniciado sin `-allow-delete`. ¿Puede eliminar instantáneas?", "options": ["No, se rechaza cualquier borrado", "Sí: `rm` y `prune` siguen funcionando; solo se rechaza el borrado físico de los datos almacenados", "Solo con la frase de contraseña del servidor", "Solo después de `maintenance`"], "answer": 1, "explain": "`-allow-delete` controla el borrado físico, por ejemplo recuperar espacio. Eliminar una instantánea es una escritura que el servidor acepta. Una copia que un cliente comprometido no pueda borrar tiene que estar fuera de su alcance."}]
troubleshoot: ["La sincronización pide una frase de contraseña: el otro almacén necesita su propio `passphrase_cmd`.", "El almacén HTTP deniega el acceso: comprueba que `auth_token` coincide con el `-token` del servidor.", "Se rechaza el token por HTTP sin cifrar: añade `insecure=true` solo en el laboratorio; en cualquier otro sitio usa HTTPS."]
---

Un almacén es un único dominio de fallo: un disco, un bucket, una credencial. La regla habitual es la 3-2-1: tres copias, en dos tipos de soporte, una de ellas externa. Plakar te permite llegar ahí con `sync`, que copia instantáneas entre almacenes; cada almacén conserva su propia clave de cifrado.

## Sincronizar

```sh
$ plakar at @lab sync to @lab2              # envía todo lo que falta en lab2
$ plakar at @lab sync <id> to @lab2         # una sola instantánea
$ plakar at @lab sync -since 7d with @lab2  # en ambos sentidos, solo la última semana
$ plakar at @lab2 sync from @lab            # trae, ejecutado desde el otro lado
```

`sync` acepta las opciones de consulta del Módulo 5 y solo transfiere los fragmentos que le faltan al destino.

## Servir un almacén por HTTP

`plakar server` expone un almacén; los clientes lo usan como un almacén `http://` o `https://`.

```sh
# en el equipo de copias de seguridad
$ plakar at @lab2 server -listen 127.0.0.1:9876 -token s3cret

# en el cliente
$ plakar store add remote http://127.0.0.1:9876 auth_token=s3cret insecure=true \
    passphrase_cmd="cat $HOME/.config/plakar/lab2.key"
$ plakar at @remote ls
```

El servidor solo transporta datos cifrados; la frase de contraseña se queda en el cliente. Sin `-allow-delete` rechaza el borrado físico de datos almacenados, así que `maintenance` no puede recuperar espacio a través de él, pero un cliente aún puede eliminar instantáneas con `rm` o `prune`. Una copia que un cliente comprometido no pueda borrar debe estar fuera de su alcance: la recoge el equipo de copias de seguridad con `sync from`, o se guarda desconectada como `.ptar`. Fuera de localhost, usa `-cert` y `-key` para HTTPS; `insecure=true` solo sirve para enviar un token por HTTP sin cifrar en un laboratorio.

## Almacenamiento remoto

La v1.1.8 incluye los conectores `fs`, `http`, `ptar`, `tar` y `stdio`. S3, SFTP y los demás son paquetes que se instalan (Módulo 11) y luego se usan de la misma manera:

```sh
$ plakar store add offsite s3://s3.eu-west-3.amazonaws.com/my-backups \
    access_key=… secret_access_key=… passphrase_cmd="pass show plakar/offsite"
$ plakar at @offsite create
$ plakar at @lab sync to @offsite
```

## Archivos portátiles: ptar

Un archivo `.ptar` es un almacén Kloset completo y cifrado en un solo archivo. Sirve para el almacenamiento en frío, los soportes extraíbles o para entregarle una copia de seguridad a alguien. Tiene su propia frase de contraseña: `ptar` pide la del almacén de origen (no ejecuta `passphrase_cmd`) y después dos veces la del nuevo archivo, que es la que darás para abrirlo más adelante.

```sh
$ plakar ptar -o ~/plakar-lab/lab.ptar -k @lab               # empaqueta un almacén existente
$ plakar ptar -o ~/plakar-lab/docs.ptar ~/plakar-lab/data/docs # copia de seguridad de rutas directamente en uno
$ plakar at ptar://$HOME/plakar-lab/lab.ptar ls
```
