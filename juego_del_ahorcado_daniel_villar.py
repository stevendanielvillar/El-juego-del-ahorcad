"""Juego del Ahorcado: versión inicial."""

import random

PALABRAS = [
    "python",
    "programacion",
    "computadora",
    "software",
    "teclado",
    "algoritmo",
]


def mostrar_palabra(palabra, letras_adivinadas):
    """Devuelve la palabra mostrando guiones en las letras no descubiertas."""
    return " ".join(
        letra if letra in letras_adivinadas else "_"
        for letra in palabra
    )


def solicitar_letra(letras_adivinadas):
    """Solicita y valida una letra que todavía no se haya utilizado."""
    while True:
        letra = input("Ingresa una letra: ").strip().lower()

        if len(letra) != 1 or not letra.isalpha():
            print("Entrada no válida. Escribe una sola letra.")
        elif letra in letras_adivinadas:
            print("Ya utilizaste esa letra. Prueba con otra.")
        else:
            return letra


def jugar():
    """Ejecuta una partida completa."""
    palabra_secreta = random.choice(PALABRAS)
    letras_adivinadas = []
    intentos = 6

    print("=" * 34)
    print("       JUEGO DEL AHORCADO")
    print("=" * 34)
    print("Adivina la palabra antes de quedarte sin intentos.")

    while intentos > 0:
        print("\nPalabra:", mostrar_palabra(palabra_secreta, letras_adivinadas))
        print("Letras utilizadas:", ", ".join(letras_adivinadas) or "Ninguna")
        print("Intentos restantes:", intentos)

        if all(letra in letras_adivinadas for letra in palabra_secreta):
            print("\n¡Felicidades! ¡Has ganado!")
            return

        letra = solicitar_letra(letras_adivinadas)
        letras_adivinadas.append(letra)

        if letra in palabra_secreta:
            print("¡Correcto! La letra está en la palabra.")
        else:
            intentos -= 1
            print("Incorrecto. Pierdes un intento.")

    print("\n¡Te has quedado sin intentos!")
    print("La palabra secreta era:", palabra_secreta)


if __name__ == "__main__":
    jugar()
