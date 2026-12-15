---
aliases: ["/courses/protect-data-with-plakar/v1/09-scheduling/"]
source_hash: "f844e2148272820457e1bae14cdfe8efa64c005dd0ffb647e9e6d025a736b8e9"
title: "Prográmalo"
layout: "lesson"
weight: 10
summary: "Copias de seguridad que se ejecutan sin ti, se ponen al día después de una interrupción y fallan de forma visible."
duration_minutes: 40
lab: "vm"
concepts: ["automation", "monitoring"]
objectives: ["Escribir un script de tarea de copia de seguridad", "Programarlo con systemd o cron", "Hacer visibles los fallos"]
why: "Las copias de seguridad que dependen de que alguien se acuerde dejan de hacerse. Una programación las convierte en rutina; informar de los fallos garantiza que alguien se entere cuando la rutina se rompe. Un temporizador que se pone al día después de una interrupción cubre el portátil que estaba cerrado a las 2 de la madrugada."
expected_outcome: "Aparecen dos ejecuciones programadas en el registro de systemd (journal), y cada una añade una instantánea `nightly` a ambos almacenes."
check: [{"q": "¿Qué hace `Persistent=true` en un temporizador de systemd?", "options": ["Mantiene el servicio en ejecución", "Ejecuta una tarea perdida en el siguiente arranque", "Guarda los registros para siempre", "Reintenta en caso de fallo"], "answer": 1, "explain": "Si la máquina estaba apagada a la hora programada, la tarea se ejecuta en cuanto vuelve a estar encendida."}, {"q": "¿Por qué empezar el script de la tarea con `set -e`?", "options": ["Por velocidad", "El primer fallo detiene el script y su código de salida llega al programador de tareas", "Activa el cifrado", "Oculta los errores"], "answer": 1, "explain": "Sin él, una copia de seguridad fallida seguida de un comando correcto informa de éxito."}, {"q": "¿Por qué la verificación completa va en una tarea semanal y no en la nocturna?", "options": ["Necesita root", "Lee todos los datos y es lenta; no hace falta a diario", "No puede ejecutarse de noche", "Elimina instantáneas"], "answer": 1, "explain": "La verificación y el mantenimiento costosos se ejecutan cada semana; la tarea nocturna sigue siendo corta."}]
troubleshoot: ["El temporizador de usuario no se ejecuta cuando cierras la sesión: `loginctl enable-linger $USER`.", "No se encuentra `plakar` dentro de la unidad: systemd usa un `PATH` mínimo; usa la ruta absoluta.", "La tarea espera una frase de contraseña: el almacén necesita `passphrase_cmd` (Módulo 7)."]
---

Requisito previo: el almacén se desbloquea sin pedir nada (`passphrase_cmd`, Módulo 7). Una tarea programada no puede escribir una frase de contraseña.

## Un script de tarea

Mantén la lógica en un único script; deja que el programador de tareas solo lo llame. `set -e` se detiene en el primer fallo para que el código de salida distinto de cero llegue al programador de tareas.

```sh
#!/bin/sh
# ~/bin/plakar-nightly
set -eu
plakar at @lab backup -check -tag nightly -job nightly @labdata
plakar at @lab sync -since 2d to @lab2
```

## Temporizador de systemd (Linux, recomendado)

Un temporizador con `Persistent=true` ejecuta una tarea perdida en el siguiente arranque; cron no lo hace.

```ini
# ~/.config/systemd/user/plakar-nightly.service
[Unit]
Description=Plakar nightly backup
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
ExecStart=%h/bin/plakar-nightly
```

```ini
# ~/.config/systemd/user/plakar-nightly.timer
[Timer]
OnCalendar=*-*-* 02:00:00
Persistent=true

[Install]
WantedBy=timers.target
```

```sh
$ systemctl --user daemon-reload
$ systemctl --user enable --now plakar-nightly.timer
$ systemctl --user list-timers plakar-nightly.timer
$ systemctl --user start plakar-nightly.service      # ejecutar una vez ahora
$ journalctl --user -u plakar-nightly.service
$ loginctl enable-linger $USER                       # ejecutar los temporizadores de usuario con la sesión cerrada
```

Las unidades de todo el sistema van en `/etc/systemd/system/` y se ejecutan como root, con el `~/.config/plakar` de root; añade `User=` para ejecutarlas como otro usuario. En un portátil, `ConditionACPower=true` en `[Unit]` omite las ejecuciones cuando funciona con batería.

## cron (lo más sencillo)

```cron
0 2 * * * $HOME/bin/plakar-nightly >> $HOME/plakar-nightly.log 2>&1
```

macOS usa launchd y Windows usa el Programador de tareas; la documentación de Plakar tiene una guía para cada uno. El script de la tarea es el mismo.
