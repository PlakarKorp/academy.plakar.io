---
aliases: ["/courses/protect-data-with-plakar/v1/11-capstone/"]
source_hash: "2d74bf6e7a9837ddcec384ae9755cdfd95f8085f3f073bb8fac9f026dd5d00ec"
title: "Proyecto final: copia de seguridad de una máquina real"
layout: "lesson"
weight: 11
summary: "Diseña una configuración a la que confiarías una máquina real y demuéstralo recuperándote de una pérdida simulada."
duration_minutes: 120
lab: "vm"
concepts: ["backup-architecture", "disaster-recovery"]
objectives: ["Diseñar y poner en marcha una configuración completa de copias de seguridad", "Recuperarse de una pérdida simulada", "Medir el tiempo de recuperación y documentarlo"]
why: "Cada lección ha cubierto una pieza. Una configuración real las necesita todas a la vez, y solo un simulacro de recuperación demuestra si encajan. La cifra con la que te quedas, cuánto tarda una recuperación completa, es una que la mayoría de las organizaciones desconoce."
expected_outcome: "Un procedimiento operativo (runbook) de una página y un tiempo de recuperación medido a partir de la copia externa únicamente."
check: []
troubleshoot: []
---

Monta una configuración de copias de seguridad a la que confiarías tu propio portátil o un servidor pequeño, y demuestra que funciona recuperándote de una pérdida simulada. Calcula entre 1 y 2 horas.

## Requisitos

- [ ] Dos almacenes en dominios de fallo distintos: uno local o en un NAS, y otro externo (S3, SFTP a otro equipo, o un `.ptar` en un soporte extraíble que vayas rotando).
- [ ] Cada almacén tiene su propia frase de contraseña, proporcionada por `passphrase_cmd` desde un gestor de secretos. Nada secreto en el historial del shell ni en los archivos de unidad.
- [ ] Al menos dos orígenes con nombre, cada uno con su propio `-job` y sus etiquetas, por ejemplo `home` y `etc`, con un archivo de exclusiones probado.
- [ ] Una tarea nocturna: `backup -check` de cada origen y después `sync to` al almacén externo.
- [ ] Una tarea semanal: `check` completo de ambos almacenes, `prune -policy` en cada uno con su propia política y después `maintenance`.
- [ ] El almacén externo conserva más historial que el local; ambas políticas se revisan en simulación antes del primer `-apply`.
- [ ] Los fallos son visibles: el programador de tareas informa de una unidad fallida y sabes dónde están los registros.

## Simulacro de recuperación

1. Elige un directorio del que hagas copia de seguridad y registra una suma de comprobación de su árbol: `find <dir> -type f -exec sha256sum {} + | sort > /tmp/before.txt`.
2. Supón que has perdido el almacén principal: cambia el nombre de su directorio o usa `plakar store set` para apuntarlo a una ubicación falsa.
3. Usando solo el almacén externo, restaura el directorio en una ubicación temporal.
4. Vuelve a calcular las sumas de comprobación del árbol restaurado y compáralas con `/tmp/before.txt`.
5. Reconstruye el almacén principal: crea un almacén nuevo, haz `sync from` desde el externo, un `check` completo y vuelve a apuntar el nombre del almacén hacia él.
6. Cronometra cada paso. El tiempo de recuperación es una cifra que deberías conocer antes de necesitarla.

## Entregable

Un procedimiento operativo (runbook) de una página: nombres y ubicaciones de los almacenes, dónde se guarda cada frase de contraseña, la programación, las políticas, cómo restaurar un archivo, cómo restaurarlo todo y el tiempo de recuperación medido.
