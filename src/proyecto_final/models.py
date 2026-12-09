from typing import Literal, TypedDict

type EstadoPartido = Literal["pendiente", "finalizado"]


class Equipo(TypedDict):
    nombre: str
    cuota: float


class Partido(TypedDict):
    id: int
    local: str
    visitante: str
    estado: EstadoPartido
    sets_local: int | None
    sets_visitante: int | None


class DatosPosicion(TypedDict):
    partidos_jugados: int
    partidos_ganados: int
    partidos_perdidos: int
    puntos: int


type FilaTabla = tuple[
    str,
    int,
    int,
    int,
    int,
    float,
]  # nombre, PJ, PG, PP, puntos, porcentaje
