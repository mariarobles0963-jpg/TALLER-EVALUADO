# Simulador de cajero automático

def main():
    saldo = 1000

    while True:
        print("\nMenú:")
        print("1. Ver saldo")
        print("2. Depositar dinero")
        print("3. Retirar dinero")
        print("4. Salir")

        opcion = input("Elija una opción: ").strip()

        if opcion == '1':
            print(f"Saldo actual: ${saldo}")
        elif opcion == '2':
            while True:
                try:
                    monto = float(input("Monto a depositar: "))
                    if monto > 0:
                        saldo += monto
                        print(f"Depósito exitoso. Nuevo saldo: ${saldo}")
                        break
                    else:
                        print("El monto debe ser positivo.")
                except ValueError:
                    print("Por favor, ingrese un número válido.")
        elif opcion == '3':
            while True:
                try:
                    monto = float(input("Monto a retirar: "))
                    if monto > 0:
                        if monto <= saldo:
                            saldo -= monto
                            print(f"Retiro exitoso. Nuevo saldo: ${saldo}")
                            break
                        else:
                            print("Saldo insuficiente.")
                            break
                    else:
                        print("El monto debe ser positivo.")
                except ValueError:
                    print("Por favor, ingrese un número válido.")
        elif opcion == '4':
            print("Gracias por usar el cajero.")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    main()