import random

def generar_contrasena(longitud):
    # Definir los caracteres posibles
    mayusculas = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    minusculas = 'abcdefghijklmnopqrstuvwxyz'
    numeros = '0123456789'
    especiales = '!@#$%'

    # Combinar todos los caracteres
    todos_caracteres = mayusculas + minusculas + numeros + especiales

    # Generar contraseña aleatoria
    contrasena = ''.join(random.choice(todos_caracteres) for _ in range(longitud))
    return contrasena

def main():
    while True:
        # Pedir longitud de la contraseña
        while True:
            try:
                longitud = int(input("Ingrese la longitud de la contraseña (8-20): "))
                if 8 <= longitud <= 20:
                    break
                else:
                    print("La longitud debe estar entre 8 y 20.")
            except ValueError:
                print("Por favor, ingrese un número válido.")

        # Generar y mostrar contraseña
        contrasena = generar_contrasena(longitud)
        print(f"Contraseña generada: {contrasena}")

        # Preguntar si quiere generar otra
        respuesta = input("¿Quieres generar otra contraseña? (s/n): ").strip().lower()
        if respuesta != 's':
            break

if __name__ == "__main__":
    main()
