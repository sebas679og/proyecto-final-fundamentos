# 🏐 Campeonato de Voleibol

**Proyecto Final 4** · Universidad de Caldas · Ingeniería Informática

**Autor:** Sebastian Orjuela Giraldo

**Fecha de entrega:** 10/12/2026

Aplicación de consola para administrar un campeonato de voleibol. Permite registrar equipos, programar encuentros, ingresar resultados y consultar la tabla de posiciones y el resumen del torneo.

## Funcionalidades

1. Registrar equipos con nombre y cuota de inscripción.
2. Consultar los equipos registrados.
3. Programar encuentros entre equipos diferentes.
4. Consultar partidos pendientes y finalizados.
5. Registrar el resultado de un partido pendiente.
6. Cambiar el nombre de un equipo y actualizarlo en sus partidos.
7. Consultar la tabla de posiciones.
8. Consultar el resumen del campeonato, incluidos los líderes y el total recaudado.

## Reglas del campeonato

- Los partidos se juegan al mejor de cinco sets; gana quien consigue tres sets.
- Resultados válidos: `3-0`, `3-1`, `3-2` y sus inversos.
- En resultados `3-0` y `3-1`, el ganador recibe 3 puntos y el perdedor 0.
- En resultados `3-2`, el ganador recibe 2 puntos y el perdedor 1.
- No se permiten nombres de equipo duplicados ni partidos de un equipo contra sí mismo.
- La tabla se ordena por puntos y luego por porcentaje de victorias.
- Los datos se mantienen en memoria y se pierden al cerrar el programa.

## Requisitos

- Python 3.15 o superior.
- [uv](https://docs.astral.sh/uv/) para sincronizar el entorno y ejecutar el proyecto.
- No requiere dependencias externas de Python.

## Instalación y ejecución

Desde la raíz del proyecto, sincroniza el entorno:

```bash
uv sync
```

Inicia la aplicación con el comando registrado por el proyecto:

```bash
uv run proyecto-final
```

También se puede ejecutar directamente el punto de entrada:

```bash
uv run python src/main.py
```

El programa muestra un menú interactivo. Selecciona `0` para salir.

## Estructura del proyecto

```text
.
├── pyproject.toml               # Metadatos, versión de Python y comando del proyecto
├── uv.lock                      # Versiones fijadas para el entorno de uv
├── README.md
└── src/
    ├── main.py                  # Punto de entrada ejecutable
    └── proyecto_final/
        ├── __init__.py          # Expone la función main del paquete
        ├── main.py              # Menú principal y coordinación de opciones
        ├── constants.py         # Estados posibles de los partidos
        ├── models.py            # Tipos de datos de equipos, partidos y tabla
        ├── input_utils.py       # Lectura y validación de datos ingresados
        ├── helpers.py           # Funciones auxiliares para equipos y partidos
        ├── teams.py             # Registro, consulta y modificación de equipos
        ├── matches.py           # Programación y registro de resultados
        └── standings.py         # Tabla de posiciones y resumen del campeonato
```

## Modelo de datos

- **Equipo:** nombre (`str`) y cuota de inscripción (`float`).
- **Partido:** identificador (`int`), nombres del equipo local y visitante (`str`), estado (`"pendiente"` o `"finalizado"`) y sets de cada equipo (`int` o `None` mientras está pendiente).

Los tipos están indicados en el código mediante anotaciones de Python y definiciones en `models.py`.
