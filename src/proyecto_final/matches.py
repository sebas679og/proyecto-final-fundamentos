from .constants import FINALIZADO, PENDIENTE
from .helpers import (
    buscar_partido_pendiente,
    elegir_equipo,
    filtrar_partidos,
    formatear_partido,
)
from .input_utils import leer_entero_en_rango
from .models import Equipo, Partido


def resultado_valido(sets_local: int, sets_visitante: int) -> bool:
    """Válidos: 3-0, 3-1, 3-2 y sus inversos."""
    return (sets_local == 3 and sets_visitante in (0, 1, 2)) or (
        sets_visitante == 3 and sets_local in (0, 1, 2)
    )


def programar_encuentro(
    equipos: list[Equipo], partidos: list[Partido], contador_id: int
) -> int:
    """Programa un encuentro y devuelve el siguiente id disponible."""
    print("\n--- PROGRAMAR ENCUENTRO ---")
    if len(equipos) < 2:
        print("  Se necesitan al menos 2 equipos registrados.")
        return contador_id

    local: Equipo = elegir_equipo(equipos, "Número del equipo local: ")
    visitante: Equipo = elegir_equipo(equipos, "Número del equipo visitante: ")

    if local["nombre"] == visitante["nombre"]:
        print("  Un equipo no puede jugar contra sí mismo.")
        return contador_id

    partidos.append(
        {
            "id": contador_id,
            "local": local["nombre"],
            "visitante": visitante["nombre"],
            "estado": PENDIENTE,
            "sets_local": None,
            "sets_visitante": None,
        }
    )
    print(
        f"  Partido #{contador_id} programado: "
        f"{local['nombre']} vs {visitante['nombre']}"
    )
    return contador_id + 1


def consultar_partidos(partidos: list[Partido]) -> None:
    """Muestra los partidos pendientes y los finalizados."""
    print("\n--- PARTIDOS PENDIENTES ---")
    pendientes: list[Partido] = filtrar_partidos(partidos, PENDIENTE)
    if not pendientes:
        print("  No hay partidos pendientes.")
    for partido in pendientes:
        print("  " + formatear_partido(partido))

    print("\n--- PARTIDOS FINALIZADOS ---")
    finalizados: list[Partido] = filtrar_partidos(partidos, FINALIZADO)
    if not finalizados:
        print("  No hay partidos finalizados.")
    for partido in finalizados:
        print("  " + formatear_partido(partido))


def registrar_resultado(partidos: list[Partido]) -> None:
    """Registra el resultado en sets de un partido pendiente."""
    print("\n--- REGISTRAR RESULTADO ---")
    pendientes: list[Partido] = filtrar_partidos(partidos, PENDIENTE)
    if not pendientes:
        print("  No hay partidos pendientes.")
        return

    for partido in pendientes:
        print("  " + formatear_partido(partido))

    id_partido: int = leer_entero_en_rango("Id del partido: ", 1, len(partidos))
    partido: Partido | None = buscar_partido_pendiente(partidos, id_partido)
    if partido is None:
        print("  Ese partido no existe o ya tiene resultado registrado.")
        return

    sets_local: int = leer_entero_en_rango(f"Sets de {partido['local']}: ", 0, 3)
    sets_visitante: int = leer_entero_en_rango(
        f"Sets de {partido['visitante']}: ", 0, 3
    )

    if not resultado_valido(sets_local, sets_visitante):
        print("  Resultado inválido. Solo 3-0, 3-1, 3-2 o sus inversos.")
        return

    partido["sets_local"] = sets_local
    partido["sets_visitante"] = sets_visitante
    partido["estado"] = FINALIZADO
    print("  Resultado registrado: " + formatear_partido(partido))
