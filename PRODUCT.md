# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Estudiantes de la Universidad de Guayaquil (confirmado: son los únicos usuarios previstos). Al comenzar el semestre reúnen el calendario académico del periodo y los sílabos de sus materias, y quieren tener sus exámenes, el avance de cada unidad y los repasos en el calendario que ya usan (Google Calendar, Outlook o el del teléfono) sin copiar fechas a mano.

## Product Purpose

Convertir el PDF del calendario académico y los PDF de los sílabos en un archivo `.ics` revisable. El éxito es que el estudiante descargue un calendario correcto en una sola sesión y sepa qué fechas son oficiales y cuáles son estimadas.

## Positioning

Las fechas salen del calendario académico oficial; los sílabos de la UG no traen fechas de evaluación. El sílabo aporta materia, unidades, temas y horas ACD, y las semanas de cada unidad se estiman en proporción a esas horas. Nada llega al calendario sin que el estudiante lo vea en una vista previa.

## Operating Context

- El estudiante sube un PDF de calendario académico (CI o CII) y uno o varios PDF de sílabos con la plantilla institucional de la UG.
- Elige cuántos días antes de cada semana de exámenes quiere el recordatorio de repaso (7 por defecto).
- Revisa una vista previa con advertencias (fechas con año o día de la semana incorrectos, filas sin descripción, sílabos ilegibles) y descarga el `.ics`.
- Se necesita cuenta para generar; la portada es pública y muestra una semana de ejemplo.

## Capabilities and Constraints

- Django con plantillas del servidor (`templates/`) y una hoja de estilos propia (`static/css/app.css`), sin framework CSS.
- Extracción síncrona; el `.ics` se guarda solo en la sesión.
- Fechas estimadas siempre marcadas como tales.
- Sin decidir: detección de conflictos en la interfaz, guardar periodos y materias en la base, IA de respaldo, despliegue.

## Brand Commitments

- Es un proyecto estudiantil, no una herramienta oficial: no usa el escudo, el logo ni la identidad oficial de la Universidad de Guayaquil, y no debe parecer un sitio institucional.
- El usuario pidió un estilo escolar y profesional con azules inspirados en la UG (restricción visual vinculante, registrada sin desarrollar).
- La interfaz está en español.

## Evidence on Hand

- Calendarios académicos reales CI y CII 2026-2027 en `tests/fixtures/calendarios/`, con resultados etiquetados.
- Medición del extractor: 29 de 29 fechas correctas en cada calendario.
- Cuatro sílabos reales analizados en `docs/formatos-silabos.md` (no versionados porque tienen nombres de docentes).
- No hay testimonios, cifras de usuarios ni aval institucional: no inventarlos.

## Product Principles

1. Lo oficial y lo estimado se distinguen siempre a simple vista.
2. El estudiante revisa antes de descargar; un error no debe llegar en silencio a su calendario.
3. Explicar con su propio semestre, no con promesas: la vista previa es la prueba.
4. Un solo flujo corto: subir, revisar, descargar.

## Accessibility & Inclusion

Uso frecuente desde el celular; textos en español claros para estudiantes de primer semestre. No se fijó un estándar formal; se asume WCAG 2.2 AA como piso.
