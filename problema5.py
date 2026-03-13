# Programa para calcular estadísticas de números ingresados

def main():
    count = 0
    suma = 0
    max_num = None
    min_num = None
    pares = 0
    impares = 0

    while True:
        try:
            num = int(input("Ingrese un número (0 para terminar): "))
            if num == 0:
                break
            count += 1
            suma += num
            if max_num is None or num > max_num:
                max_num = num
            if min_num is None or num < min_num:
                min_num = num
            if num % 2 == 0:
                pares += 1
            else:
                impares += 1
        except ValueError:
            print("Por favor, ingrese un número válido.")

    if count > 0:
        promedio = suma / count
        print(f"\nCantidad total de números: {count}")
        print(f"Suma de todos: {suma}")
        print(f"Promedio: {promedio:.2f}")
        print(f"Número mayor: {max_num}")
        print(f"Número menor: {min_num}")
        print(f"Cantidad de números pares: {pares}")
        print(f"Cantidad de números impares: {impares}")
    else:
        print("No se ingresaron números.")

if __name__ == "__main__":
    main()
