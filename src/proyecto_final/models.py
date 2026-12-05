from typing import Literal, TypeAlias, TypedDict


EstadoPartido: TypeAlias = Literal["pendiente", "finalizado"]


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
    pj: int
    pg: int
    pp: int
    pts: int


FilaTabla: TypeAlias = tuple[str, int, int, int, int, float]
