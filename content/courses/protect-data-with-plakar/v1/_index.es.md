---
source_hash: "ac6c8dc6400735a943c153b7234d0b6cab2bf809b53c7275d24733e099f2830d"
title: "Protege tus datos con Plakar"
layout: "course-version"
summary: "Copia de seguridad, restauración, integridad, retención y programación de tareas, practicadas de principio a fin en tu propia máquina."
level: "beginner"
duration_hours: 8
prerequisites: ["Soltura con un shell Unix: archivos, directorios, variables de entorno"]
objectives: ["Explicar la regla 3-2-1, el RPO y el RTO, y aplicarlos con almacenes independientes", "Hacer una copia de seguridad, restaurarla y demostrar que la restauración es idéntica al origen", "Detectar la corrupción y explicar por qué importan las copias independientes", "Proteger las claves de cifrado sin exponerlas", "Escribir, previsualizar y aplicar una política de retención", "Programar copias de seguridad verificadas y hacer visibles los fallos"]
skills: ["Copia de seguridad", "Restauración y simulacros de restauración", "Verificación de integridad", "Gestión de claves", "Replicación externa", "Políticas de retención", "Programación de tareas y monitorización"]
plakar: ">=1.1.8 <1.2"
teacher_resources: true
certificate: "none"
version: "1.0.0"
status: "published"
---

Diez módulos te llevan desde la instalación de Plakar hasta copias de seguridad programadas, verificadas, en varias copias y con una política de retención. Cada módulo consta de una breve explicación, un recorrido guiado y después ejercicios. Los docentes obtienen las soluciones detalladas a través del Programa para docentes.

**Público.** Soltura con un shell Unix. No se necesitan conocimientos previos de Plakar ni de herramientas de copia de seguridad.

**Versión.** Plakar Community v1.1.8 (la versión estable actual). Los comandos y las opciones siguen las páginas de manual de la v1.1.8; ejecuta `plakar help <command>` para comprobarlos en tu instalación.

**Duración.** Unas 4 horas para los módulos 1–8, más 1–2 horas para el proyecto final.

## Convenciones

- Las líneas con `$` son comandos que escribes. Las líneas sin `$` son salida o contenido de archivos.
- `<id>` representa un ID de instantánea mostrado por `plakar ls`. Basta con un prefijo corto.
- Los ejercicios se gradúan por dificultad: ★ práctica directa, ★★ combinar comandos, ★★★ reflexionar a fondo.
