"""Semana que se muestra en el inicio, a partir del .ics que el estudiante generó."""

from dataclasses import dataclass, field
from datetime import date, timedelta

from icalendar import Calendar

from extractor.models import SilaboExtraido, Unidad

MESES = ("ENE", "FEB", "MAR", "ABR", "MAY", "JUN", "JUL", "AGO", "SEP", "OCT", "NOV", "DIC")
DIAS = ("LUN", "MAR", "MIÉ", "JUE", "VIE", "SÁB", "DOM")
ICONOS = {
    "Examen": "examen",
    "Repaso": "repaso",
    "Unidad": "unidad",
    "Evaluación": "evaluacion",
    "Universidad": "universidad",
}


@dataclass(frozen=True)
class EventoSemana:
    titulo: str
    categoria: str
    inicio: date
    fin: date

    @property
    def icono(self) -> str:
        return ICONOS.get(self.categoria, "universidad")


@dataclass
class Dia:
    fecha: date
    eventos: list[EventoSemana] = field(default_factory=list)

    @property
    def mes(self) -> str:
        return MESES[self.fecha.month - 1]

    @property
    def nombre(self) -> str:
        return DIAS[self.fecha.weekday()]


@dataclass(frozen=True)
class Franja:
    """Evento de varios días dibujado como una banda sobre las columnas de la semana."""

    evento: EventoSemana
    desde: int
    hasta: int

    @property
    def texto_fechas(self) -> str:
        inicio, fin = self.evento.inicio, self.evento.fin
        desde = f"{inicio.day} {MESES[inicio.month - 1].lower()}"
        return f"{desde} – {fin.day} {MESES[fin.month - 1].lower()}"


@dataclass
class Semana:
    lunes: date
    dias: list[Dia]
    es_actual: bool
    franjas: list[Franja] = field(default_factory=list)

    @property
    def fila_dias(self) -> int:
        return len(self.franjas) + 2


def leer_eventos(contenido: str | bytes) -> list[EventoSemana]:
    eventos = []
    for vevento in Calendar.from_ical(contenido).walk("VEVENT"):
        inicio = vevento.decoded("DTSTART")
        fin = vevento.decoded("DTEND") - timedelta(days=1) if "DTEND" in vevento else inicio
        categorias = vevento.get("CATEGORIES")
        categoria = str(categorias.cats[0]) if categorias and categorias.cats else ""
        eventos.append(EventoSemana(str(vevento["SUMMARY"]), categoria, inicio, fin))
    return sorted(eventos, key=lambda e: (e.inicio, e.titulo))


def semana_destacada(eventos: list[EventoSemana], hoy: date) -> Semana | None:
    """La semana actual si tiene eventos; si no, la del próximo evento; si no, la del último."""
    if not eventos:
        return None
    lunes_actual = hoy - timedelta(days=hoy.weekday())
    domingo_actual = lunes_actual + timedelta(days=6)
    if any(e.inicio <= domingo_actual and e.fin >= lunes_actual for e in eventos):
        referencia = hoy
    else:
        proximos = [e.inicio for e in eventos if e.inicio > hoy]
        referencia = min(proximos) if proximos else eventos[-1].inicio
    lunes = referencia - timedelta(days=referencia.weekday())
    dias = []
    for n in range(7):
        fecha = lunes + timedelta(days=n)
        dias.append(Dia(fecha, [e for e in eventos if e.inicio <= fecha <= e.fin]))
    return Semana(lunes=lunes, dias=dias, es_actual=lunes == lunes_actual)


def semana_de_ejemplo() -> Semana:
    """Semana real del calendario CII 2026-2027, para quien todavía no tiene cuenta."""
    eventos = [
        EventoSemana("Día de difuntos", "Universidad", date(2026, 11, 2), date(2026, 11, 2)),
        EventoSemana(
            "Independencia de Cuenca", "Universidad", date(2026, 11, 3), date(2026, 11, 3)
        ),
        EventoSemana(
            "Gestión de la Configuración: empieza la unidad 2",
            "Unidad",
            date(2026, 11, 4),
            date(2026, 11, 4),
        ),
    ]
    semana = semana_destacada(eventos, hoy=date(2026, 11, 2))
    semana.es_actual = False
    return semana


DIAS_DE_UN_RANGO_LARGO = 21


def semanas_del_plan(eventos_plan, hoy: date) -> tuple[list[Semana], list[EventoSemana]]:
    """Agrupa los eventos de la planificación por semana para la vista previa.

    Los eventos de un día van en su columna, los de varios días se dibujan como franjas y los
    que duran más de tres semanas (matrículas de todo el ciclo, por ejemplo) se listan aparte.
    """
    eventos = [
        EventoSemana(e.titulo, e.categoria, e.rango.inicio, e.rango.fin) for e in eventos_plan
    ]
    largos = [e for e in eventos if (e.fin - e.inicio).days + 1 > DIAS_DE_UN_RANGO_LARGO]
    cortos = [e for e in eventos if e not in largos]
    if not cortos:
        return [], largos
    lunes = min(e.inicio for e in cortos)
    lunes -= timedelta(days=lunes.weekday())
    ultimo = max(e.fin for e in cortos)
    lunes_actual = hoy - timedelta(days=hoy.weekday())
    semanas = []
    while lunes <= ultimo:
        domingo = lunes + timedelta(days=6)
        dias = []
        for n in range(7):
            fecha = lunes + timedelta(days=n)
            dias.append(Dia(fecha, [e for e in cortos if e.inicio == e.fin == fecha]))
        franjas = [
            Franja(
                e,
                (max(e.inicio, lunes) - lunes).days + 1,
                (min(e.fin, domingo) - lunes).days + 2,
            )
            for e in cortos
            if e.inicio != e.fin and e.inicio <= domingo and e.fin >= lunes
        ]
        if franjas or any(d.eventos for d in dias):
            semanas.append(Semana(lunes, dias, lunes == lunes_actual, franjas))
        lunes += timedelta(days=7)
    return semanas, largos


def carnets_de_ejemplo() -> list[SilaboExtraido]:
    """Tres materias de la muestra de sílabos (docs/formatos-silabos.md), para la portada."""

    def silabo(asignatura: str, codigo: str, semestre: str, horas: tuple[int, ...]):
        unidades = tuple(Unidad(n, f"Unidad {n}", h) for n, h in enumerate(horas, start=1))
        return SilaboExtraido(asignatura, codigo, semestre, unidades)

    return [
        silabo("Estructura de Datos", "0311313", "3", (4, 12, 18, 14)),
        silabo("Construcción de Software", "0311611", "6", (27, 11, 10)),
        silabo("Gestión de la Configuración del Software", "0311911", "9", (10, 20, 18)),
    ]
