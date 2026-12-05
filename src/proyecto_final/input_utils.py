def leer_texto(mensaje: str) -> str:
    """Pide un texto no vacío."""
    while True:
        texto: str = input(mensaje).strip()
        if texto:
            return texto
        print("  El texto no puede estar vacío.")


def leer_decimal_no_negativo(mensaje: str) -> float:
    """Pide un número decimal mayor o igual a 0."""
    while True:
        try:
            valor: float = float(input(mensaje).strip().replace(",", "."))
            if valor >= 0:
                return valor
            print("  El valor no puede ser negativo.")
        except ValueError:
            print("  Ingrese un número válido (ejemplo: 50000 o 0).")


def leer_entero_en_rango(mensaje: str, minimo: int, maximo: int) -> int:
    """Pide un entero entre minimo y maximo (inclusive)."""
    while True:
        try:
            valor: int = int(input(mensaje).strip())
            if minimo <= valor <= maximo:
                return valor
            print(f"  Ingrese un número entre {minimo} y {maximo}.")
        except ValueError:
            print("  Ingrese un número entero válido.")
