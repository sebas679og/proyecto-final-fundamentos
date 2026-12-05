from .constants import FINALIZADO, PENDIENTE
from .helpers import filtrar_partidos
from .models import DatosPosicion, Equipo, FilaTabla, Partido


def calcular_puntos(sets_local: int, sets_visitante: int) -> tuple[int, int]:
    """
    Devuelve (puntos_local, puntos_visitante).
    3-0 o 3-1: ganador 3 y perdedor 0. 3-2: ganador 2 y perdedor 1.
    """
    diferencia_corta: bool = (sets_local == 3 and sets_visitante == 2) or (
        sets_visitante == 3 and sets_local == 2
    )
    puntos_ganador: int = 2 if diferencia_corta else 3
    puntos_perdedor: int = 1 if diferencia_corta else 0

    if sets_local > sets_visitante:
        return puntos_ganador, puntos_perdedor
    return puntos_perdedor, puntos_ganador


def construir_tabla(equipos: list[Equipo], partidos: list[Partido]) -> list[FilaTabla]:
    """Calcula PJ, PG, PP, puntos y porcentaje de victorias por equipo."""
    tabla: dict[str, DatosPosicion] = {
        equipo["nombre"]: {"pj": 0, "pg": 0, "pp": 0, "pts": 0}
        for equipo in equipos
    }

    for partido in filtrar_partidos(partidos, FINALIZADO):
        sets_local: int | None = partido["sets_local"]
        sets_visitante: int | None = partido["sets_visitante"]
        assert sets_local is not None and sets_visitante is not None
        puntos_local, puntos_visitante = calcular_puntos(sets_local, sets_visitante)

        local: DatosPosicion = tabla[partido["local"]]
        visitante: DatosPosicion = tabla[partido["visitante"]]
        local["pj"] += 1
        visitante["pj"] += 1
        local["pts"] += puntos_local
        visitante["pts"] += puntos_visitante

        if sets_local > sets_visitante:
            local["pg"] += 1
            visitante["pp"] += 1
        else:
            visitante["pg"] += 1
            local["pp"] += 1

    filas: list[FilaTabla] = []
    for nombre, datos in tabla.items():
        porcentaje: float = datos["pg"] / datos["pj"] * 100 if datos["pj"] else 0.0
        filas.append(
            (nombre, datos["pj"], datos["pg"], datos["pp"], datos["pts"], porcentaje)
        )

    filas.sort(key=lambda fila: (fila[4], fila[5]), reverse=True)
    return filas


def mostrar_tabla(equipos: list[Equipo], partidos: list[Partido]) -> None:
    """Imprime la tabla de posiciones."""
    print("\n--- TABLA DE POSICIONES ---")
    if not equipos:
        print("  No hay equipos registrados.")
        return

    filas: list[FilaTabla] = construir_tabla(equipos, partidos)
    print(f"{'#':<3}{'Equipo':<22}{'PJ':>4}{'PG':>4}{'PP':>4}{'Pts':>5}{'% Vic':>9}")
    print("-" * 51)
    for posicion, fila in enumerate(filas, start=1):
        nombre, pj, pg, pp, puntos, porcentaje = fila
        print(
            f"{posicion:<3}{nombre[:21]:<22}{pj:>4}{pg:>4}{pp:>4}"
            f"{puntos:>5}{porcentaje:>8.1f}%"
        )


def obtener_lideres(filas: list[FilaTabla]) -> list[str]:
    """Devuelve los equipos con más puntos, incluidos los empates."""
    if not filas or filas[0][1] == 0:
        return []
    max_puntos: int = filas[0][4]
    return [fila[0] for fila in filas if fila[4] == max_puntos and fila[1] > 0]


def calcular_total_recaudado(equipos: list[Equipo]) -> float:
    """Suma las cuotas de inscripción de todos los equipos."""
    return sum((equipo["cuota"] for equipo in equipos), start=0.0)


def mostrar_resumen(equipos: list[Equipo], partidos: list[Partido]) -> None:
    """Imprime el resumen general del campeonato."""
    print("\n--- RESUMEN DEL CAMPEONATO ---")
    pendientes: int = len(filtrar_partidos(partidos, PENDIENTE))
    finalizados: int = len(filtrar_partidos(partidos, FINALIZADO))
    lideres: list[str] = obtener_lideres(construir_tabla(equipos, partidos))

    print(f"  Partidos pendientes:  {pendientes}")
    print(f"  Partidos finalizados: {finalizados}")
    if not lideres:
        print("  Líder(es): aún no hay partidos finalizados.")
    else:
        print("  Líder(es): " + ", ".join(lideres))
    print(
        "  Total recaudado por inscripciones: "
        f"${calcular_total_recaudado(equipos):,.2f}"
    )
