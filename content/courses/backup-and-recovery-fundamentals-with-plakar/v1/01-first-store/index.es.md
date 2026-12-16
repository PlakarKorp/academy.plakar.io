---
aliases: ["/courses/protect-data-with-plakar/v1/01-first-store/"]
source_hash: "d2f29ff7676a345e03f54f417738362f89089ba8ff7be68b056b0f48c7e17a84"
title: "Instala Plakar y crea un almacén"
layout: "lesson"
weight: 2
summary: "Un binario `plakar` que funciona y un almacén Kloset cifrado y vacío en el laboratorio."
duration_minutes: 40
lab: "container"
concepts: ["repository", "encryption-at-rest", "deduplication"]
objectives: ["Instalar Plakar en tu sistema", "Crear un almacén Kloset cifrado", "Explicar por qué un almacén de copias de seguridad está cifrado por defecto"]
why: "Una copia de seguridad solo es tan segura como el lugar donde se guarda. Las copias suelen acabar en un almacenamiento en el que confías menos que en el original: un bucket en la nube, un NAS, un disco externo. Cifrar el almacén significa que un disco robado o un bucket con fugas no revela nada. Plakar cifra por defecto, así que la opción segura es la fácil."
expected_outcome: "`plakar version` muestra v1.1.8 o posterior, y `plakar at $S ls` se ejecuta sin errores y no lista ninguna instantánea."
check: [{"q": "Pierdes la frase de contraseña de un almacén cifrado. ¿Qué puedes recuperar?", "options": ["Todo, con `plakar create -reset`", "Nada: los datos no se pueden descifrar", "Solo los nombres de los archivos", "Todo, pidiéndoselo al equipo de Plakar"], "answer": 1, "explain": "Plakar no guarda ninguna copia de tu clave. Sin la frase de contraseña, los datos no se pueden descifrar, ni por ti ni por nadie."}, {"q": "Sin `at`, ¿qué almacén usa un comando `plakar`?", "options": ["El directorio actual", "`~/.plakar`", "`/var/backups`", "Ninguno: falla"], "answer": 1, "explain": "`~/.plakar` es el almacén por defecto. En este curso siempre se indica `at` para que nunca lo toques por accidente."}, {"q": "¿Por qué dos archivos con nombres distintos pueden compartir espacio en un almacén?", "options": ["Plakar comprime los nombres", "Los fragmentos se direccionan por el hash de su contenido", "Plakar solo conserva el archivo más reciente", "No pueden"], "answer": 1, "explain": "Los fragmentos se nombran por su contenido. Un contenido idéntico produce fragmentos idénticos, se llame como se llame el archivo."}]
troubleshoot: ["`plakar: command not found`: el binario no está en tu `PATH`. Abre un shell nuevo o compruébalo con `which plakar`.", "Código de salida 77 en `ls`: frase de contraseña incorrecta, o `PLAKAR_PASSPHRASE` no está exportada en este shell.", "macOS se niega a ejecutar el binario: apruébalo en Ajustes del Sistema, Privacidad y seguridad."]
---

## Conceptos

| Término | Qué es |
| --- | --- |
| Almacén Kloset | El repositorio que contiene tus copias de seguridad. Un directorio, un bucket, una ruta SFTP, un archivo `.ptar`… Cifrado por defecto. |
| Instantánea | Una ejecución de copia de seguridad inmutable. Se identifica por un ID; lleva metadatos (etiquetas, nombre, trabajo…). |
| Fragmento | Los datos se dividen en fragmentos definidos por el contenido, direccionados por su hash. Un fragmento que ya está en el almacén nunca se escribe dos veces: eso es la deduplicación. |
| Origen (conector de importación) | De dónde vienen los datos: el sistema de archivos local por defecto, o S3, SFTP, una base de datos… mediante integraciones. |
| Destino (conector de exportación) | Dónde escribe una restauración: un directorio local por defecto, o un destino remoto. |

Todos los comandos tienen la forma `plakar [at <store>] <subcommand> …`. Sin `at`, Plakar usa `~/.plakar`. En este curso siempre indicamos `at $S`.

## Instalación

| Plataforma | Comando |
| --- | --- |
| macOS | `brew install plakarkorp/tap/plakar` (después aprueba el binario en Ajustes del Sistema → Privacidad y seguridad) |
| Debian / Ubuntu | Añade el repositorio APT y luego `sudo apt-get install plakar` (pasos completos más abajo) |
| Fedora / RPM | Añade `/etc/yum.repos.d/plakar.repo` y luego `sudo dnf install plakar` |
| Arch | `yay -S plakar` |
| Cualquiera, con Go ≥ 1.26.10 | `go install github.com/PlakarKorp/plakar@v1.1.8` |
| Windows / otras | Binario de plakar.io/download, colocado en tu `PATH` |

Debian / Ubuntu paso a paso:

```sh
$ sudo apt-get install -y curl gnupg2
$ curl -fsSL https://plakar.io/dist/keys/plakar-packages.gpg | sudo gpg --dearmor -o /usr/share/keyrings/plakar.gpg
$ echo "deb [signed-by=/usr/share/keyrings/plakar.gpg] https://plakar.io/dist/repos/deb/ stable main" | sudo tee /etc/apt/sources.list.d/plakar.list
$ sudo apt-get update && sudo apt-get install plakar
```

Compruébalo:

```sh
$ plakar version
```

## Prepara el laboratorio

Todo ocurre en un directorio de prácticas desechable, para que nunca toques `~/.plakar` ni datos reales:

```sh
$ mkdir -p ~/plakar-lab && cd ~/plakar-lab
$ export S=~/plakar-lab/store          # el almacén Kloset que vamos a crear
$ export PLAKAR_PASSPHRASE='lab-only-passphrase'   # solo para el laboratorio; el módulo 7 lo sustituye
```

Crea un pequeño conjunto de datos con texto, binarios y un árbol anidado:

```sh
$ mkdir -p data/docs data/src data/media data/tmp
$ for i in $(seq 1 20); do echo "note $i: $(date)" > data/docs/note$i.md; done
$ printf 'package main\n\nfunc main() {}\n' > data/src/main.go
$ head -c $((20*1024*1024)) /dev/urandom > data/media/blob.bin
$ echo scratch > data/tmp/cache.tmp
```

Para reiniciar el laboratorio en cualquier momento: `rm -rf ~/plakar-lab` y vuelve a hacer la preparación.

## Crea un almacén

```sh
$ plakar at $S create
```

Como `PLAKAR_PASSPHRASE` está definida, Plakar no la pide. Sin ella, `create` pide la frase de contraseña dos veces. Si pierdes la frase de contraseña, los datos se pierden: no hay forma de recuperarlos.

Un almacén sin cifrar requiere `create -plaintext`, y todos los comandos posteriores sobre él se niegan a ejecutarse a menos que `PLAKAR_INSECURE_PLAINTEXT` esté definida. Evítalo fuera de las pruebas.
