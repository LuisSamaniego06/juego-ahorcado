"""Capa de lógica: reglas del juego. Aquí no se usa print() ni input()."""

import random

from datos import PALABRAS

LETRAS_VALIDAS = "abcdefghijklmnñopqrstuvwxyz"


def elegir_palabra():
    """Devuelve una tupla (palabra, pista) elegida al azar."""
    return random.choice(PALABRAS)


def normalizar(texto):
    """Pasa a minúsculas, quita espacios y tildes (la ñ se conserva)."""
    texto = texto.strip().lower()
    return texto.translate(str.maketrans("áéíóúü", "aeiouu"))


def es_letra_valida(letra):
    """True solo si es exactamente una letra del alfabeto."""
    return len(letra) == 1 and letra in LETRAS_VALIDAS


def ocultar_palabra(palabra, usadas):
    """Muestra las letras acertadas y un guion bajo en las demás."""
    visible = []
    # Bucle: revisa la palabra letra por letra
    for letra in palabra:
        if letra in usadas:
            visible.append(letra)
        else:
            visible.append("_")
    return " ".join(visible)
