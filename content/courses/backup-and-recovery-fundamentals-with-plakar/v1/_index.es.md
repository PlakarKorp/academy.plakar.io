---
aliases: ["/courses/protect-data-with-plakar/v1/"]
source_hash: "6797d46a7c1ddf60eba329baabe9c82604d9817d4e1bb9f5e1bff8f2a67a3065"
title: "Fundamentos de copia de seguridad y recuperación"
layout: "course-version"
summary: "Copia de seguridad, restauración, integridad, retención y programación de tareas, practicadas de principio a fin con Plakar, una herramienta de copia de seguridad de código abierto, en tu propia máquina."
level: "beginner"
duration_hours: 9
prerequisites: ["Soltura con un shell Unix: archivos, directorios, variables de entorno"]
objectives: ["Explicar la regla 3-2-1, el RPO y el RTO, y aplicarlos con almacenes independientes", "Hacer una copia de seguridad, restaurarla y demostrar que la restauración es idéntica al origen", "Detectar la corrupción y explicar por qué importan las copias independientes", "Proteger las claves de cifrado sin exponerlas", "Escribir, previsualizar y aplicar una política de retención", "Programar copias de seguridad verificadas y hacer visibles los fallos"]
skills: ["Copia de seguridad", "Restauración y simulacros de restauración", "Verificación de integridad", "Gestión de claves", "Replicación externa", "Políticas de retención", "Programación de tareas y monitorización"]
plakar: ">=1.1.8 <1.2"
teacher_resources: true
certificate: "none"
version: "1.0.0"
status: "published"
---

Once módulos y un proyecto final te llevan desde los fundamentos de la copia de seguridad hasta copias de seguridad programadas, verificadas, en varias copias y con una política de retención. El primer módulo no necesita ningún software; cada uno de los demás consta de una breve explicación, un recorrido guiado y después ejercicios. Los docentes obtienen las soluciones detalladas a través del Programa para docentes.

**Público.** Soltura con un shell Unix. No se necesitan conocimientos previos de Plakar ni de herramientas de copia de seguridad.

**Versión.** Plakar Community v1.1.8 (la versión estable actual). Los comandos y las opciones siguen las páginas de manual de la v1.1.8; ejecuta `plakar help <command>` para comprobarlos en tu instalación.

**Duración.** Unas 7 horas para los once módulos (de 30 a 50 minutos cada uno), más 1–2 horas para el proyecto final.

## Convenciones

- Las líneas con `$` son comandos que escribes. Las líneas sin `$` son salida o contenido de archivos.
- `<id>` representa un ID de instantánea mostrado por `plakar ls`. Basta con un prefijo corto.
- Los ejercicios se gradúan por dificultad: ★ práctica directa, ★★ combinar comandos, ★★★ reflexionar a fondo.
