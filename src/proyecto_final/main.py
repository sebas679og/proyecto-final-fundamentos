from .input_utils import leer_entero_en_rango
from .matches import consultar_partidos, programar_encuentro, registrar_resultado
from .standings import mostrar_resumen, mostrar_tabla
from .teams import consultar_equipos, modificar_nombre_equipo, registrar_equipo
from .models import Equipo, Partido


def mostrar_menu() -> None:
    print("\n=========== CAMPEONATO DE VOLEIBOL ===========")
    print("1. Registrar equipo")
    print("2. Consultar equipos")
    print("3. Programar encuentro")
    print("4. Consultar partidos (pendientes y finalizados)")
    print("5. Registrar resultado de un partido")
    print("6. Modificar nombre de un equipo")
    print("7. Tabla de posiciones")
    print("8. Resumen del campeonato")
    print("0. Salir")


def main() -> None:
    equipos: list[Equipo] = []
    partidos: list[Partido] = []
    siguiente_id: int = 1
    opcion: int = -1

    while opcion != 0:
        mostrar_menu()
        opcion = leer_entero_en_rango("Seleccione una opción: ", 0, 8)

        match opcion:
            case 1:
                registrar_equipo(equipos)
            case 2:
                consultar_equipos(equipos)
            case 3:
                siguiente_id = programar_encuentro(equipos, partidos, siguiente_id)
            case 4:
                consultar_partidos(partidos)
            case 5:
                registrar_resultado(partidos)
            case 6:
                modificar_nombre_equipo(equipos, partidos)
            case 7:
                mostrar_tabla(equipos, partidos)
            case 8:
                mostrar_resumen(equipos, partidos)
            case _:
                print("\nHasta pronto.")
