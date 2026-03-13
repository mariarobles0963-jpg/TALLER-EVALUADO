import random

def main():
    user_wins = 0
    comp_wins = 0
    options = ['piedra', 'papel', 'tijera']

    while True:
        user_choice = input("Elige: piedra, papel o tijera (o 'salir' para terminar): ").lower().strip()

        if user_choice == 'salir':
            break

        if user_choice not in options:
            print("Opción inválida.")
            continue

        comp_choice = random.choice(options)

        print(f"Tú elegiste: {user_choice}")
        print(f"La máquina eligió: {comp_choice}")

        if user_choice == comp_choice:
            print("Empate!")
        elif (user_choice == 'piedra' and comp_choice == 'tijera') or \
             (user_choice == 'tijera' and comp_choice == 'papel') or \
             (user_choice == 'papel' and comp_choice == 'piedra'):
            print("¡Ganaste!")
            user_wins += 1
        else:
            print("Perdiste!")
            comp_wins += 1

    print(f"\nVictorias tuyas: {user_wins}")
    print(f"Victorias de la máquina: {comp_wins}")

if __name__ == "__main__":
    main()