from .constants import FINALIZADO, PENDIENTE
from .input_utils import leer_entero_en_rango
from .models import Equipo, EstadoPartido, Partido


def nombre_existe(equipos: list[Equipo], nombre: str) -> bool:
    """Indica si ya hay un equipo con ese nombre, sin distinguir mayúsculas."""
    return any(equipo["nombre"].lower() == nombre.lower() for equipo in equipos)


def filtrar_partidos(
    partidos: list[Partido], estado: EstadoPartido
) -> list[Partido]:
    """Devuelve los partidos que tienen el estado indicado."""
    return [partido for partido in partidos if partido["estado"] == estado]


def buscar_partido_pendiente(
    partidos: list[Partido], id_partido: int
) -> Partido | None:
    """Devuelve el partido pendiente con ese id, o None si no existe."""
    for partido in partidos:
        if partido["id"] == id_partido and partido["estado"] == PENDIENTE:
            return partido
    return None


def formatear_partido(partido: Partido) -> str:
    """Convierte un partido en una línea de texto."""
    texto: str = f"#{partido['id']}  {partido['local']} vs {partido['visitante']}"
    if partido["estado"] == FINALIZADO:
        texto += f"  ->  {partido['sets_local']} - {partido['sets_visitante']}"
    else:
        texto += "  (pendiente)"
    return texto


def mostrar_lista_equipos(equipos: list[Equipo]) -> None:
    """Imprime los equipos numerados."""
    for indice, equipo in enumerate(equipos, start=1):
        print(f"  {indice}. {equipo['nombre']}  |  Cuota: ${equipo['cuota']:,.2f}")


def elegir_equipo(equipos: list[Equipo], mensaje: str) -> Equipo:
    """Muestra los equipos y devuelve el elegido por número."""
    mostrar_lista_equipos(equipos)
    posicion: int = leer_entero_en_rango(mensaje, 1, len(equipos))
    return equipos[posicion - 1]
