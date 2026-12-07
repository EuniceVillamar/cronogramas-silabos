---
name: cronogramas
description: Cada materia es una credencial verificable, con código, horas y un sello de oficial o estimado.
colors:
  marino: "#0B2A5B"
  marino-2: "#163B78"
  marino-borde: "#29487F"
  azul: "#1D4FA3"
  azul-hover: "#173F84"
  azul-claro: "#7FA3DE"
  niebla: "#AFC3E6"
  cielo: "#E9EFF8"
  cielo-2: "#F5F8FD"
  laminado: "#FFFFFF"
  linea: "#C9D6EA"
  tinta: "#0E1B33"
  suave: "#4A5B78"
  oro: "#F2B705"
  ambar-fondo: "#FFF6DB"
  ambar-borde: "#E2BE4E"
  ambar-tinta: "#5E4500"
  error: "#B3261E"
  error-fondo: "#FDECEA"
  ok: "#1E6B45"
typography:
  display:
    fontFamily: "Archivo, Segoe UI, system-ui, sans-serif"
    fontSize: "54px"
    fontWeight: 800
    lineHeight: 1.02
    letterSpacing: "-0.04em"
  numeral:
    fontFamily: "Archivo, Segoe UI, system-ui, sans-serif"
    fontSize: "34px"
    fontWeight: 800
    lineHeight: 1
    letterSpacing: "-0.04em"
    fontFeature: "tnum"
  headline:
    fontFamily: "Archivo, Segoe UI, system-ui, sans-serif"
    fontSize: "27px"
    fontWeight: 800
    lineHeight: 1.1
    letterSpacing: "-0.025em"
  title:
    fontFamily: "Archivo, Segoe UI, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 700
    lineHeight: 1.25
  body:
    fontFamily: "Archivo, Segoe UI, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.55
  label:
    fontFamily: "Archivo, Segoe UI, system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 700
  dia:
    fontFamily: "Archivo, Segoe UI, system-ui, sans-serif"
    fontSize: "11px"
    fontWeight: 700
    letterSpacing: "0.05em"
  codigo:
    fontFamily: "JetBrains Mono, ui-monospace, Consolas, monospace"
    fontSize: "13px"
    fontWeight: 700
    letterSpacing: "0.06em"
  codigo-evento:
    fontFamily: "JetBrains Mono, ui-monospace, Consolas, monospace"
    fontSize: "10.5px"
    fontWeight: 700
rounded:
  segmento: "2px"
  sello: "4px"
  evento: "7px"
  control: "8px"
  modulo: "10px"
  carnet: "12px"
  pastilla: "999px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "10px"
  lg: "14px"
  xl: "18px"
  area: "22px 26px"
components:
  button-primary:
    backgroundColor: "{colors.azul}"
    textColor: "{colors.laminado}"
    typography: "{typography.title}"
    rounded: "{rounded.control}"
    padding: "11px 18px"
  button-primary-hover:
    backgroundColor: "{colors.azul-hover}"
  button-primary-grande:
    padding: "14px 22px"
  button-secondary:
    backgroundColor: "{colors.laminado}"
    textColor: "{colors.marino}"
    rounded: "{rounded.control}"
    padding: "11px 18px"
  button-disabled:
    backgroundColor: "#DCE3EE"
    textColor: "#7B8AA3"
    rounded: "{rounded.control}"
    padding: "11px 18px"
  carnet:
    backgroundColor: "{colors.laminado}"
    rounded: "{rounded.carnet}"
  carnet-banda:
    backgroundColor: "{colors.marino}"
    textColor: "{colors.laminado}"
    typography: "{typography.codigo}"
    padding: "7px 14px"
  carnet-banda-ilegible:
    backgroundColor: "#55647D"
    textColor: "{colors.laminado}"
  evento-oficial:
    backgroundColor: "{colors.marino}"
    textColor: "{colors.laminado}"
    rounded: "{rounded.evento}"
    padding: "7px 9px"
  evento-estimado:
    backgroundColor: "{colors.laminado}"
    textColor: "{colors.azul}"
    rounded: "{rounded.evento}"
    padding: "5px 7px"
  evento-tema:
    backgroundColor: "{colors.cielo}"
    textColor: "{colors.marino}"
    rounded: "{rounded.evento}"
    padding: "7px 9px"
  aviso:
    backgroundColor: "{colors.ambar-fondo}"
    textColor: "#3D2E00"
    rounded: "{rounded.modulo}"
    padding: "12px 14px"
  aviso-error:
    backgroundColor: "{colors.error-fondo}"
    textColor: "#5A1410"
    rounded: "{rounded.modulo}"
    padding: "12px 14px"
  campo:
    backgroundColor: "{colors.laminado}"
    textColor: "{colors.tinta}"
    rounded: "{rounded.control}"
    padding: "11px 12px"
  modulo:
    backgroundColor: "{colors.laminado}"
    rounded: "{rounded.modulo}"
  modulo-pestana:
    backgroundColor: "{colors.cielo-2}"
    textColor: "{colors.marino}"
    typography: "{typography.label}"
    padding: "8px 14px"
  pestanas-activa:
    backgroundColor: "{colors.marino}"
    textColor: "{colors.laminado}"
    rounded: "6px"
    padding: "6px 14px"
  riel:
    backgroundColor: "{colors.marino}"
    textColor: "{colors.laminado}"
    width: "224px"
    padding: "24px 18px"
  paso-activo:
    backgroundColor: "{colors.laminado}"
    textColor: "{colors.marino}"
    rounded: "{rounded.control}"
    padding: "9px 11px"
  hoy-sello:
    backgroundColor: "{colors.oro}"
    textColor: "{colors.marino}"
    rounded: "{rounded.sello}"
    padding: "1px 6px"
  franja-examenes:
    backgroundColor: "{colors.marino}"
    textColor: "{colors.laminado}"
    rounded: "{rounded.evento}"
    padding: "7px 10px"
---

# Design System: cronogramas

<!-- Fuente: docs/propuesta-ui/index.html (mundo "Carnet estudiantil"). Reemplaza el aspecto ciruela con papel cuadriculado que aún llevan templates/ y static/css/app.css; ese aspecto no es parte de este sistema. -->

## Overview

**Creative North Star: "Carnet estudiantil"**

Cada materia es una credencial verificable: una tarjeta blanca laminada con una banda marino que lleva el código del sílabo y el semestre en monoespaciada, el nombre de la materia y una barra que reparte el semestre según las horas ACD de cada unidad. Todo el sistema gira alrededor de esa pieza y de un sello binario que se lee de un vistazo: lo que sale del calendario académico va con relleno marino sólido; lo estimado por horas va con contorno punteado azul.

La pantalla de trabajo es un riel marino a la izquierda con los tres pasos (subir, revisar, descargar), un fondo cielo y módulos blancos con filete azul grisáceo. La densidad es la de una herramienta de revisión: semanas de seis días con numerales grandes, eventos compactos y carnets apilados como índice de materias. Los azules evocan a la UG sin usar escudo, logo ni identidad oficial; el oro es escaso y solo marca dónde está el estudiante (el paso actual y «hoy»).

Se rechaza el panel SaaS genérico de tarjetas blancas sin carácter y el calendario mensual de categoría como vista principal.

**Key Characteristics:**
- La credencial (carnet) como unidad de información y firma visual del sistema.
- Sello binario oficial/estimado: relleno marino frente a contorno punteado azul.
- Riel marino con pasos numerados; fondo cielo; superficies blancas laminadas con filete.
- Oro solo para el paso activo y «hoy»; ámbar solo para advertencias.
- Archivo para todo el texto; JetBrains Mono solo para códigos y datos.

## Colors

Una familia de azules de la UG sobre fondo cielo, con un oro de señal y un ámbar de advertencia como únicos cálidos.

### Primary
- **Marino credencial** (#0B2A5B): riel lateral, barra superior, bandas de los carnets, pestaña activa, titulares y numerales de día. En eventos, es el sello de «oficial»: un evento con relleno marino viene del calendario académico.
- **Azul acción** (#1D4FA3): botón primario, enlaces, borde de campo enfocado, segmentos impares de la barra de horas y el contorno punteado de lo estimado. Hover del botón en Azul profundo (#173F84).

### Secondary
- **Oro de paso** (#F2B705): círculo del paso activo en el riel, segmento activo de la barra de progreso móvil, código de semestre dentro de la banda del carnet y el sello «HOY». Nada más.

### Tertiary
- **Ámbar de revisión** (fondo #FFF6DB, borde #E2BE4E, título #5E4500, icono #9A6B00): exclusivo del aviso de fechas para revisar.
- **Error** (#B3261E sobre #FDECEA): campo con error, aviso de credenciales, carnet ilegible.
- **Correcto** (#1E6B45): estado «Leído» de un sílabo y fechas encontradas.

### Neutral
- **Cielo** (#E9EFF8): fondo de toda la aplicación y relleno de los eventos de tema de unidad.
- **Cielo claro** (#F5F8FD): pestaña de módulo, día de hoy, zona para soltar archivos.
- **Laminado** (#FFFFFF): carnets, módulos, campos y botón secundario.
- **Filete** (#C9D6EA): bordes de módulos, carnets, campos y divisiones entre días.
- **Tinta** (#0E1B33): texto principal.
- **Tinta suave** (#4A5B78): texto secundario, ayudas, leyendas, nombres de día.
- **Niebla** (#AFC3E6): texto secundario sobre marino (subtítulo de marca, pie del riel, código de la franja de exámenes).
- **Borde de riel** (#29487F): divisor y avatar del riel, tramos pendientes de la barra de progreso móvil.
- **Azul tenue** (#7FA3DE): segmentos pares de la barra de horas y borde punteado de la zona para soltar.
- **Marino 2** (#163B78): hover de enlaces sobre marino.

### Named Rules
**The Sello Binario Rule.** Relleno marino significa «del calendario UG»; contorno punteado azul de 2px sobre blanco significa «estimado por horas». El punteado es exclusivo de lo estimado (y de la zona para soltar archivos, que no es un evento). Ningún otro evento usa contorno punteado, y ningún evento estimado lleva relleno.

**The Oro Escaso Rule.** El oro marca dónde está el estudiante: el paso activo y «hoy». No se usa para botones, avisos, decoración ni énfasis.

**The Ámbar Solo Avisa Rule.** El ámbar aparece únicamente en advertencias que piden una decisión del estudiante (una fecha para revisar). Nunca como acento.

## Typography

**Display Font:** Archivo (con Segoe UI, system-ui, sans-serif)
**Body Font:** Archivo
**Label/Mono Font:** JetBrains Mono (con ui-monospace, Consolas, monospace)

**Character:** Una grotesca de pesos altos y tracking negativo para titulares y numerales, que da el tono de credencial impresa; una monoespaciada que solo aparece donde hay un dato que verificar.

### Hierarchy
- **Display** (800, 54px, 1.02, -0.04em): titular de la portada pública. En el celular baja a 34px/1.05.
- **Numeral** (800, 34px, 1, -0.04em, cifras tabulares): número del día en la vista de semana, en marino.
- **Headline** (800, 27px, 1.1, -0.025em): título de pantalla («Revisa tu semestre», «Sube tus documentos»), en marino.
- **Title** (700, 16px, 1.25): nombre de la materia en el carnet; también el peso del texto de botones (700, 15px).
- **Body** (400, 16px, 1.55): texto corrido; el área de la aplicación trabaja a 15px y las ayudas a 13–13.5px.
- **Label** (700, 13px): pestaña de módulo y cabeceras de sección.
- **Día** (700, 11px, 0.05em, mayúsculas): nombre del día bajo el numeral.
- **Código** (JetBrains Mono 700, 13px, 0.06em): código de materia y semestre en la banda del carnet. En eventos baja a 10.5px, opacidad 0.85, sobre la línea del título.

### Named Rules
**The Mono Es Dato Rule.** JetBrains Mono solo para códigos de materia, semestre, unidad (`0311313 · U3`) y etiquetas de origen (`UG`, `REPASO`, `EXÁMENES`). Nunca para prosa, botones ni titulares.

**The Numeral Grande Rule.** El día se reconoce por su número: 34px, peso 800, cifras tabulares. El nombre del día va debajo, pequeño y en mayúsculas.

## Layout

Escritorio (lienzo de referencia 1280 × 800): una rejilla de dos columnas con el riel fijo a 224px y el área de trabajo con relleno de 22px × 26px y separación vertical de 16px. La cabecera del área alinea el título a la izquierda y, a la derecha, las pestañas Semana/Mes/Lista y la acción principal. El cuerpo se divide en contenido principal y una columna lateral de 300–330px que apila el aviso y los carnets con 12px de separación.

La vista de semana es una rejilla de seis días (lunes a sábado) separados por filetes verticales; cada día tiene relleno de 10px × 9px y apila sus eventos con 6px. La semana de exámenes se marca con una franja marino que cruza los cinco días hábiles bajo los numerales.

Ritmo: separaciones de 4, 8, 10, 14 y 18px. Los carnets se alinean en rejillas de tres columnas con 14px.

Celular (390px): el riel se convierte en una barra marino superior con el título y una barra de progreso de tres tramos (oro en el paso actual); la semana pasa a agenda por día dentro de un módulo; el botón principal queda fijo abajo, a lo ancho, sobre una franja blanca con filete superior.

## Elevation & Depth

Sistema mayormente plano por capas tonales: fondo cielo, superficies blancas con filete de 1px. La única sombra del sistema es la del carnet, que lo separa como objeto físico laminado; los módulos y avisos no llevan sombra.

### Shadow Vocabulary
- **Laminado** (`box-shadow: 0 2px 6px rgba(11,42,91,.08), 0 8px 24px rgba(11,42,91,.06)`): carnets, la tarjeta de ingreso y la pestaña activa del conmutador Iniciar sesión / Crear cuenta. Sombra tintada de marino, nunca gris neutro.
- **Halo de foco** (`box-shadow: 0 0 0 3px rgba(29,79,163,.18)`): campo enfocado, junto al borde azul.

### Named Rules
**The Solo El Carnet Flota Rule.** La sombra laminado pertenece a la credencial y a superficies de una sola pieza (la tarjeta de ingreso). Los módulos de trabajo se separan con filete, no con sombra.

## Shapes

Esquinas suavemente redondeadas y escalonadas por tamaño: 12px para el carnet, 10px para módulos y avisos, 8px para botones, campos, pestañas y pasos, 7px para eventos, 4px para el sello «HOY» y 2px para los segmentos de la barra de horas. Los números de paso son círculos de 26px con borde de 2px. Bordes siempre de 1px en filete (#C9D6EA), salvo campos (1.5px) y el contorno de lo estimado (2px punteado). Los contenedores con banda recortan su contenido (`overflow: hidden`) para que la banda siga la esquina.

## Components

### Buttons
Directos y sólidos; el texto dice qué pasa después.
- **Shape:** esquinas de 8px, borde de 2px (transparente en el primario).
- **Primary:** azul acción con texto blanco, 700 15px, relleno 11px × 18px; icono de trazo de 18px a la izquierda con 8px de separación. Variante grande: 14px × 22px a 16px para la acción final de cada paso.
- **Hover / Focus:** el primario oscurece a azul profundo; el secundario cambia su borde de filete a azul.
- **Secondary:** blanco con texto marino y borde de filete.
- **Disabled:** gris azulado (#DCE3EE) con texto #7B8AA3 y cursor no permitido.

### Chips
- **Style:** pastilla blanca (999px) con filete, 13.5px 600 en tinta suave, relleno 5px × 12px. Uso informativo (datos de ejemplo, aclaraciones), no interactivo.

### Cards / Containers
- **Módulo:** blanco, esquinas de 10px, filete de 1px, sin sombra. Abre con una pestaña en cielo claro (label 13px marino, relleno 8px × 14px) que puede llevar un dato secundario alineado a la derecha en tinta suave.
- **Aviso:** fondo ámbar, borde ámbar, esquinas de 10px, relleno 12px × 14px, icono de alerta a la izquierda y título en negrita. Variante de error con los tonos de error. Puede contener botones compactos (6px × 10px, 13px).

### Inputs / Fields
- **Style:** blanco, borde de 1.5px en filete, esquinas de 8px, 500 15px, relleno 11px × 12px; etiqueta 700 14px encima con 6px; ayuda 13px en tinta suave debajo.
- **Focus:** borde azul con halo azul al 18%.
- **Error:** borde rojo y la ayuda pasa a rojo en 600, nombrando el problema.

### Navigation
- **Riel:** marino de 224px con marca (800 20px, subtítulo en niebla), lista de pasos y, al pie, resumen del periodo y usuario separados por un divisor de borde de riel. Paso pendiente: texto #C8D6EE con círculo de borde #6F8FC6. Paso hecho: círculo relleno #9FB7DE. Paso activo: fila blanca con texto marino y círculo oro.
- **Pestañas Semana/Mes/Lista:** contenedor blanco con filete y 3px de relleno; la opción activa en marino con texto blanco.
- **Celular:** barra marino superior con barra de progreso de tres tramos de 5px.

### Carnet de materia (signature)
Banda marino con el código a la izquierda y el semestre en oro a la derecha (JetBrains Mono 700 13px); cuerpo blanco con el nombre de la materia, una línea de datos (horas ACD, unidades) y la barra de horas: segmentos de 10px de alto, proporcionales a las horas de cada unidad, alternando azul acción y azul tenue. Puede cerrar con una línea de estado (Leído en verde, problema en rojo). Variante ilegible: banda gris pizarra (#55647D) con «SIN CÓDIGO».

### Eventos y semana (signature)
- **Oficial:** relleno marino, texto blanco; código de origen `UG`.
- **Estimado:** contorno punteado azul de 2px sobre blanco, texto azul; código de materia y unidad.
- **Tema de unidad:** relleno cielo, texto marino.
- **Exámenes y repasos:** relleno marino con texto en 600 y código en niebla; la franja de exámenes cruza los días hábiles de esa semana.
- **Día de hoy:** fondo cielo claro y sello «HOY» en oro antes del nombre del día.
- **Leyenda:** siempre debajo de la semana, con una muestra de 22 × 12px por cada tipo de evento visible.

## Do's and Don'ts

### Do:
- **Do** marcar cada evento con su origen: relleno marino (#0B2A5B) para el calendario UG, contorno punteado azul de 2px (#1D4FA3) para lo estimado.
- **Do** mostrar cada materia como carnet: banda marino con código y semestre en JetBrains Mono, nombre, horas ACD y barra de horas proporcional.
- **Do** acompañar toda vista de semana con su leyenda de tipos de evento.
- **Do** usar el fondo cielo (#E9EFF8) con superficies blancas y filete de 1px (#C9D6EA); la sombra laminado solo en carnets.
- **Do** escribir los botones con el resultado de la acción («Generar vista previa», «Descargar .ics»).

### Don't:
- **Don't** usar el oro (#F2B705) fuera del paso activo y «hoy».
- **Don't** usar contorno punteado en ningún evento que no sea estimado, ni rellenar un evento estimado.
- **Don't** usar JetBrains Mono para prosa, botones o titulares.
- **Don't** usar el escudo, el logo ni la identidad oficial de la Universidad de Guayaquil.
- **Don't** convertir la vista principal en el calendario mensual de categoría ni en un panel de tarjetas blancas genéricas.
- **Don't** usar el ámbar para nada que no sea una advertencia que pide decisión.
