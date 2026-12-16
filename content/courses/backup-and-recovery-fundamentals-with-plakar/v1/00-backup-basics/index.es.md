---
source_hash: "3d7bb3bfa1c76b6c3317980ce7e6a32c2d25ac560367158b2f34bfe9558f5f6d"
title: "Fundamentos de la copia de seguridad"
layout: "lesson"
weight: 1
summary: "Qué es una copia de seguridad, de qué protege y las pocas reglas que sigue todo plan de copias de seguridad, antes de tocar ninguna herramienta."
duration_minutes: 40
lab: "none"
concepts: ["backup", "recovery-point-objective", "recovery-time-objective", "3-2-1-rule", "failure-domains"]
objectives: ["Nombrar los incidentes a los que debe sobrevivir una copia de seguridad", "Distinguir una copia de seguridad de una copia, una sincronización, un RAID y una instantánea del sistema de archivos", "Fijar un objetivo de punto de recuperación (RPO) y un objetivo de tiempo de recuperación (RTO) para un conjunto de datos", "Aplicar la regla 3-2-1 y explicar por qué solo una restauración sirve de prueba"]
why: "Las herramientas cambian; las preguntas no. ¿Qué puede salir mal, cuánto puedes permitirte perder, en cuánto tiempo debes volver a funcionar y cómo sabes que funcionará? Responde primero a eso y cualquier herramienta de copia de seguridad, Plakar incluida, se convierte en la forma de llevar a cabo un plan en lugar de ser el plan en sí."
expected_outcome: "Para un conjunto de datos que te importa, sabes decir a qué debe sobrevivir, cuáles son su RPO y su RTO, y dónde estarían sus tres copias."
check: [{"q": "Se borra por error un archivo en un portátil que se sincroniza con un almacenamiento en la nube. ¿Qué pasa con la copia en la nube?", "options": ["Conserva el archivo para siempre", "También se borra, en la siguiente sincronización", "Pasa automáticamente a una copia de seguridad", "La sincronización se niega a borrar archivos"], "answer": 1, "explain": "Una sincronización reproduce el estado actual, errores incluidos. Algunos servicios guardan una papelera durante un tiempo, pero eso no es una copia de seguridad versionada e independiente."}, {"q": "Tus copias de seguridad se ejecutan cada noche a la 1:00. Un disco falla a las 18:00. ¿Cuánto puedes perder como máximo?", "options": ["Nada", "Unas 17 horas de trabajo", "Una semana", "Solo los archivos abiertos a las 18:00"], "answer": 1, "explain": "Se pierde todo lo que cambió desde la última copia de seguridad. La frecuencia de las copias fija el objetivo de punto de recuperación (RPO)."}, {"q": "El RAID 1 replica dos discos en espejo. ¿De qué protege?", "options": ["Un borrado accidental", "Un ransomware", "El fallo de un disco", "Un incendio en la sala de servidores"], "answer": 2, "explain": "El RAID mantiene una máquina en marcha cuando falla un disco. Un borrado, o un cifrado por ransomware, se replica en los dos discos a la vez."}, {"q": "¿Cuándo sabes que una copia de seguridad funciona?", "options": ["Cuando la tarea de copia de seguridad informa de que ha terminado bien", "Cuando el almacén crece", "Cuando has restaurado a partir de ella y comparado el resultado", "Cuando está cifrada"], "answer": 2, "explain": "Solo una restauración demuestra que los datos pueden volver. Una tarea de copia de seguridad que termina bien solo demuestra que se escribió algo."}]
troubleshoot: ["`rsync: command not found`: instálalo con tu gestor de paquetes, o sáltate la demostración; el resto del módulo no necesita ningún software.", "¿No sabes qué datos importan más? Pregúntate qué dolería más si desapareciera esta noche, y qué costaría más reconstruir."]
---

Este módulo no usa ninguna herramienta de copia de seguridad. Plantea lo que toda copia de seguridad debe conseguir, para que cada módulo siguiente responda a una pregunta que ya te haces.

## Qué sale mal

Los datos rara vez se pierden de forma espectacular. Las causas habituales, ordenadas aproximadamente de más a menos frecuentes:

| Incidente | Ejemplo |
| --- | --- |
| Error humano | Un archivo borrado o sobrescrito, el directorio equivocado vaciado |
| Fallo de hardware | Un disco muere, un portátil no arranca |
| Fallo de software | Un error o una caída corrompe un archivo o una base de datos |
| Robo o pérdida | Un portátil olvidado en un tren, un teléfono robado |
| Acción maliciosa | Un ransomware cifra todos los archivos que alcanza; un intruso borra datos |
| Desastre en el sitio | Un incendio, una inundación o una sobretensión destruye todas las máquinas de un mismo lugar |

Algunos incidentes se notan enseguida. Otros, como una corrupción silenciosa o una intrusión, se descubren semanas después. Un plan tiene que cubrir ambos.

## Copias que no son copias de seguridad

Varios mecanismos comunes parecen una protección, pero cada uno cubre solo una parte de la tabla anterior.

| Mecanismo | Protege contra | No protege contra |
| --- | --- | --- |
| Una copia manual en el mismo disco | Un archivo sobrescrito por error | El fallo del disco, el robo, un ransomware |
| Sincronización (almacenamiento en la nube, espejo) | La pérdida de un dispositivo | El borrado y el cifrado: también se sincronizan |
| RAID | El fallo de un disco | El borrado, la corrupción, un ransomware, un desastre |
| Instantánea del sistema de archivos | Errores recientes, que se deshacen rápido | La pérdida del disco o de la máquina que las contiene |

Una **copia de seguridad** es una copia que está:

- **separada** del original, para que un mismo incidente no pueda destruir ambos;
- **versionada**, para poder volver a antes del error, la corrupción o el ataque;
- **lista para restaurar**, en un tiempo conocido, por alguien que sabe cómo hacerlo.

## Una demostración: sincronizar no es hacer una copia de seguridad

Pruébalo en un directorio temporal. Solo necesitas un shell y `rsync`.

```sh
$ mkdir -p /tmp/sync-demo/src && cd /tmp/sync-demo
$ echo "important" > src/report.txt
$ rsync -a --delete src/ mirror/      # "copia de seguridad" en espejo
$ rm src/report.txt                   # un error
$ rsync -a --delete src/ mirror/      # la siguiente ejecución programada
$ ls mirror/
```

El espejo está vacío: el error se copió fielmente. Una copia de seguridad versionada aún tendría el `report.txt` del día anterior. Limpia con `rm -rf /tmp/sync-demo`.

## Cuánto puedes perder, en cuánto tiempo debes volver

Dos cifras convierten "necesitamos copias de seguridad" en un plan.

| Objetivo | Pregunta | Lo determina |
| --- | --- | --- |
| Objetivo de punto de recuperación (RPO) | ¿Cuánto trabajo reciente puedes permitirte perder? | La frecuencia de tus copias de seguridad |
| Objetivo de tiempo de recuperación (RTO) | ¿Cuánto tiempo puedes estar sin los datos? | La rapidez con la que puedes restaurar, y desde dónde |

Una carpeta de documentos compartidos puede aceptar un RPO de un día y un RTO de una hora. La base de datos de pedidos de una tienda puede necesitar un RPO de minutos. Un archivo de fotos puede aceptar un día sin servicio. Datos distintos, cifras distintas: fíjalas por conjunto de datos, no por máquina.

También importa hasta dónde puedes retroceder. Si una corrupción se detecta a las tres semanas, un historial de copias de una semana no sirve de nada. Cuánto tiempo conservas las versiones antiguas es la **política de retención**.

## La regla 3-2-1

La regla práctica habitual:

- **3** copias de los datos: el original y dos copias de seguridad;
- en **2** tipos de almacenamiento, para que un mismo fallo no afecte a ambas;
- **1** de ellas externa, fuera del alcance de un desastre local.

Cada copia debería ser su propio **dominio de fallo**: un disco, un lugar y unas credenciales distintos. Frente al ransomware, al menos una copia debería además estar fuera del alcance de las máquinas que protege: desconectada, o en un almacenamiento en el que esas máquinas no puedan escribir ni borrar.

## Solo una restauración sirve de prueba

Una tarea de copia de seguridad que informa de que ha terminado bien demuestra que se escribió algo. Solo una restauración, comparada con el original, demuestra que los datos vuelven. Los equipos de trabajo que nunca ensayan una restauración descubren durante el incidente que falta una clave, que un directorio estaba excluido o que una restauración tarda tres días.

Las copias de seguridad también hay que protegerlas. Contienen una copia de todo, a menudo en un almacenamiento en el que confías menos que en el original, así que se **cifran**, y la clave se guarda en un lugar al que puedas llegar cuando la máquina original ya no exista.

## Lo que viene en el curso

| Idea | Módulo |
| --- | --- |
| Un almacén versionado, cifrado y separado | 2 y 3 |
| Restaurar y demostrar la restauración | 4 |
| Detectar la corrupción | 6 |
| Proteger la clave de cifrado | 7 |
| Varias copias independientes, externas | 8 |
| Política de retención | 9 |
| Copias de seguridad que se ejecutan a su hora e informan de sus fallos | 10 |
| Un simulacro de recuperación completo, medido frente al RPO y al RTO | 12 |
