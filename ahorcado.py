"""Juego del Ahorcado. Capa de interfaz: entrada y salida por consola."""

from datos import INTENTOS_MAXIMOS
from logica import (elegir_palabra, es_letra_valida, gano, letra_para_pista,
                    normalizar, ocultar_palabra)

# Un dibujo por cada cantidad de errores (de 0 a 6)
DIBUJOS = [
    "  +---+\n      |\n      |\n      |\n     ===",
    "  +---+\n  O   |\n      |\n      |\n     ===",
    "  +---+\n  O   |\n  |   |\n      |\n     ===",
    "  +---+\n  O   |\n /|   |\n      |\n     ===",
    "  +---+\n  O   |\n /|\\  |\n      |\n     ===",
    "  +---+\n  O   |\n /|\\  |\n /    |\n     ===",
    "  +---+\n  O   |\n /|\\  |\n / \\  |\n     ===",
]


def jugar_partida():
    """Juega una partida completa. Devuelve True si el jugador gana."""
    palabra, pista = elegir_palabra()
    usadas = set()          # letras ya jugadas, sin repetidos
    intentos = INTENTOS_MAXIMOS

    print("\nPista:", pista)

    # Bucle principal: se repite mientras queden intentos
    while intentos > 0:
        print(DIBUJOS[INTENTOS_MAXIMOS - intentos])
        print("Palabra:", ocultar_palabra(palabra, usadas))
        print("Intentos:", intentos)
        print("Letras usadas:", " ".join(sorted(usadas)))

        letra = normalizar(input("Escribe una letra (o ? para revelar una): "))

        if letra == "?":
            # Revelar una letra cuesta un intento; no se permite en el último
            if intentos == 1:
                print("No puedes pedir ayuda en el último intento.")
                continue
            letra = letra_para_pista(palabra, usadas)
            usadas.add(letra)
            intentos -= 1
            print("Se reveló la letra:", letra)
        elif not es_letra_valida(letra):
            print("Entrada no válida: escribe una sola letra.")
            continue
        elif letra in usadas:
            print("Ya usaste esa letra.")
            continue
        else:
            usadas.add(letra)
            if letra in palabra:
                print("¡Correcto!")
            else:
                intentos -= 1
                print("Esa letra no está.")

        if gano(palabra, usadas):
            print("\n¡Ganaste! La palabra era:", palabra)
            return True

    print(DIBUJOS[-1])
    print("\nPerdiste. La palabra era:", palabra)
    return False


def main():
    """Controla las partidas y el marcador."""
    ganadas = 0
    perdidas = 0
    seguir = "s"

    print("=== JUEGO DEL AHORCADO ===")
    while seguir == "s":
        if jugar_partida():
            ganadas += 1
        else:
            perdidas += 1
        print(f"Marcador -> Ganadas: {ganadas} | Perdidas: {perdidas}")
        seguir = normalizar(input("¿Jugar otra vez? (s/n): "))

    print("Gracias por jugar.")


if __name__ == "__main__":
    main()
