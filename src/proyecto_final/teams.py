from .helpers import (
    elegir_equipo,
    formatear_partido,
    mostrar_lista_equipos,
    nombre_existe,
)
from .input_utils import leer_decimal_no_negativo, leer_texto
from .models import Equipo, Partido


def registrar_equipo(equipos: list[Equipo]) -> None:
    """Registra un equipo con nombre y cuota de inscripción."""
    print("\n--- REGISTRAR EQUIPO ---")
    nombre: str = leer_texto("Nombre del equipo: ")
    if nombre_existe(equipos, nombre):
        print("  Ya existe un equipo con ese nombre.")
        return
    cuota: float = leer_decimal_no_negativo("Cuota de inscripción (0 si no paga): ")
    equipos.append({"nombre": nombre, "cuota": cuota})
    print(f"  Equipo '{nombre}' registrado.")


def consultar_equipos(equipos: list[Equipo]) -> None:
    """Muestra los equipos registrados."""
    print("\n--- EQUIPOS REGISTRADOS ---")
    if not equipos:
        print("  No hay equipos registrados.")
        return
    mostrar_lista_equipos(equipos)


def modificar_nombre_equipo(equipos: list[Equipo], partidos: list[Partido]) -> None:
    """Cambia el nombre de un equipo y lo actualiza en sus partidos."""
    print("\n--- MODIFICAR NOMBRE DE EQUIPO ---")
    if not equipos:
        print("  No hay equipos registrados.")
        return

    equipo: Equipo = elegir_equipo(equipos, "Número del equipo a modificar: ")
    nombre_anterior: str = equipo["nombre"]
    nombre_nuevo: str = leer_texto("Nuevo nombre: ")

    if (
        nombre_nuevo.lower() != nombre_anterior.lower()
        and nombre_existe(equipos, nombre_nuevo)
    ):
        print("  Ya existe un equipo con ese nombre.")
        return

    partidos_antes: list[str] = [
        formatear_partido(partido)
        for partido in partidos
        if nombre_anterior in (partido["local"], partido["visitante"])
    ]

    equipo["nombre"] = nombre_nuevo
    for partido in partidos:
        if partido["local"] == nombre_anterior:
            partido["local"] = nombre_nuevo
        if partido["visitante"] == nombre_anterior:
            partido["visitante"] = nombre_nuevo

    partidos_despues: list[str] = [
        formatear_partido(partido)
        for partido in partidos
        if nombre_nuevo in (partido["local"], partido["visitante"])
    ]

    print("\n  ANTES:")
    print(f"    Equipo: {nombre_anterior}")
    for linea in partidos_antes:
        print("    " + linea)
    print("  DESPUÉS:")
    print(f"    Equipo: {nombre_nuevo}")
    for linea in partidos_despues:
        print("    " + linea)
