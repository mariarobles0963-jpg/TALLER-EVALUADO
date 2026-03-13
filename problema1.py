# Programa para gestionar calificaciones de estudiantes

def main():
    estudiantes = []
    total_calificaciones = 0

    for i in range(5):
        print(f"\nEstudiante {i+1}:")

        # Pedir nombre
        nombre = input("Nombre: ").strip()
        while not nombre:
            nombre = input("Nombre no puede estar vacío. Nombre: ").strip()

        # Pedir edad con validación
        while True:
            try:
                edad = int(input("Edad: "))
                if 5 <= edad <= 100:
                    break
                else:
                    print("La edad debe estar entre 5 y 100.")
            except ValueError:
                print("Por favor, ingrese un número válido para la edad.")

        # Pedir calificación con validación
        while True:
            try:
                calificacion = float(input("Calificación (0-5): "))
                if 0 <= calificacion <= 5:
                    break
                else:
                    print("La calificación debe estar entre 0 y 5.")
            except ValueError:
                print("Por favor, ingrese un número válido para la calificación.")

        # Agregar estudiante a la lista
        estudiantes.append({
            'nombre': nombre,
            'edad': edad,
            'calificacion': calificacion
        })
        total_calificaciones += calificacion

    # Encontrar estudiante con calificación más alta
    max_calif = max(estudiantes, key=lambda x: x['calificacion'])
    print(f"\nEstudiante con la calificación más alta: {max_calif['nombre']} ({max_calif['calificacion']})")

    # Encontrar estudiante con calificación más baja
    min_calif = min(estudiantes, key=lambda x: x['calificacion'])
    print(f"Estudiante con la calificación más baja: {min_calif['nombre']} ({min_calif['calificacion']})")

    # Calificación promedio
    promedio = total_calificaciones / 5
    print(f"Calificación promedio: {promedio:.2f}")

if __name__ == "__main__":
    main()
