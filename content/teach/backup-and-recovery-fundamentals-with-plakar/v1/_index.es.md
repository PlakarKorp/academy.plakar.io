---
aliases: ["/teach/protect-data-with-plakar/v1/"]
source_hash: "5855fdeee06981dd05c6923bb52f2c12be8fa49e04fae7ba4be10556f072d5e1"
title: "Guía docente: Fundamentos de copia de seguridad y recuperación"
layout: "teaching-guide"
course: "/courses/backup-and-recovery-fundamentals-with-plakar"
version: "v1"
summary: "Planes de clase, duraciones, preparación del aula y pautas de evaluación para la versión 1 del curso."
---

## Preparación del aula

- **Equipos.** Un equipo con Linux o macOS por estudiante, o una máquina virtual Linux. Los estudiantes con Windows pueden usar WSL 2. Las lecciones 10 y 11 necesitan systemd y SSH, lo que resulta más sencillo en una máquina virtual Linux.
- **Software.** Plakar v1.1.8 o posterior dentro de la serie v1.1, instalado antes de la primera sesión. La lección 2 indica los comandos de instalación para cada plataforma.
- **Red.** Las lecciones 1 a 10 funcionan sin internet una vez instalado Plakar. La lección 11 instala un paquete de integración desde el servidor de paquetes de Plakar, lo que requiere internet y un inicio de sesión gratuito, o bien un paquete preparado de antemano.
- **Disco.** Unos 200 MB libres por estudiante para el directorio de prácticas y los almacenes.
- **Datos.** Los estudiantes solo usan el directorio de prácticas creado en la lección 2. Recuérdales que no apunten los comandos a datos reales.

## Calendario sugerido

El curso cabe en seis sesiones de 90 minutos, más el proyecto final como trabajo calificado:

| Sesión | Lecciones |
| --- | --- |
| 1 | 1 y 2 |
| 2 | 3 y 4 |
| 3 | 5 y 6 |
| 4 | 7 y 8 |
| 5 | 9 y 10 |
| 6 | 11 y, a continuación, presentación del enunciado del proyecto final |
| Proyecto | Proyecto final, de 1 a 2 semanas, calificado |

## Pautas de evaluación

Los ejercicios son formativos. Los estudiantes pueden comprobar su propio trabajo con el resultado esperado y las preguntas para comprobar sus conocimientos de cada lección.

Para la evaluación sumativa, usa el proyecto final. Califícalo según las evidencias que produce el estudiante: su manual de procedimientos, sus almacenes y una breve explicación oral del simulacro de recuperación. Criterios sugeridos:

| Criterio | Qué observar |
| --- | --- |
| Corrección | Los almacenes, los orígenes, la programación de tareas y las políticas funcionan según lo especificado; `check` se supera en ambos almacenes |
| Evidencias | El simulacro de recuperación está documentado con los comandos, las sumas de verificación antes y después, y los tiempos medidos |
| Comprensión | El estudiante sabe explicar la regla 3-2-1, el RPO y el RTO, y por qué tomó cada decisión de su configuración |
| Gestión de claves | Ninguna frase de contraseña en el historial del shell, en los archivos de unidad ni en la configuración subida (commit) a un repositorio |
| Seguridad | Las políticas de retención se probaron en modo simulación antes de aplicarlas; no se puso en riesgo ningún dato real |

Se están preparando rúbricas módulo por módulo y un corrector automático para los ejercicios verificables.

## Materiales para el profesorado

Las soluciones detalladas de cada ejercicio y la configuración de referencia del proyecto final están disponibles para los docentes a través del [Programa para docentes](../../../educators/). No se publican en este sitio.

## Impresión

Cada lección se imprime correctamente desde el navegador: la navegación y los botones se ocultan, y los ejercicios y las preguntas para comprobar los conocimientos se conservan.
