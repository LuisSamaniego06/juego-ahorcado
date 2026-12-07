"""Juego del Ahorcado. Avance inicial (Paso 1): un solo turno."""

from datos import INTENTOS_MAXIMOS
from logica import elegir_palabra, es_letra_valida, normalizar, ocultar_palabra


def main():
    """Elige una palabra, pide una letra y muestra el resultado."""
    palabra, pista = elegir_palabra()
    usadas = set()
    intentos = INTENTOS_MAXIMOS

    print("=== JUEGO DEL AHORCADO ===")
    print("Pista:", pista)
    print("Palabra:", ocultar_palabra(palabra, usadas))

    letra = normalizar(input("Escribe una letra: "))

    # Condicionales: validar la entrada y comprobar el acierto
    if not es_letra_valida(letra):
        print("Entrada no válida: escribe una sola letra.")
    elif letra in palabra:
        usadas.add(letra)
        print("¡Correcto!", ocultar_palabra(palabra, usadas))
    else:
        intentos -= 1
        print("Esa letra no está.")

    print("Intentos restantes:", intentos)


if __name__ == "__main__":
    main()
