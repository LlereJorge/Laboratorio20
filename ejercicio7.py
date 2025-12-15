estudiantes = []

def agregar_estudiante():
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    promedio = float(input("Promedio: "))
    estudiante = {"nombre": nombre, "edad": edad, "promedio": promedio}
    estudiantes.append(estudiante)
    print("Estudiante agregado.\n")

def mostrar_estudiantes():
    if not estudiantes:
        print("No hay estudiantes registrados.\n")
        return
    for idx, est in enumerate(estudiantes, 1):
        print(f"{idx}. {est['nombre']}, {est['edad']} años, promedio {est['promedio']}")
    print()

def mejor_promedio():
    if not estudiantes:
        print("No hay estudiantes registrados.\n")
        return
    mejor = max(estudiantes, key=lambda x: x["promedio"])
    print(f"Mejor promedio: {mejor['nombre']} con {mejor['promedio']}\n")

def buscar_nombre():
    nombre = input("Nombre a buscar: ")
    encontrados = [est for est in estudiantes if est["nombre"].lower() == nombre.lower()]
    if encontrados:
        for est in encontrados:
            print(f"{est['nombre']}, {est['edad']} años, promedio {est['promedio']}")
    else:
        print("No encontrado.\n")

def eliminar_nombre():
    nombre = input("Nombre a eliminar: ")
    global estudiantes
    nuevos = [est for est in estudiantes if est["nombre"].lower() != nombre.lower()]
    if len(nuevos) == len(estudiantes):
        print("No encontrado.\n")
    else:
        estudiantes = nuevos
        print("Estudiante(s) eliminado(s).\n")

def menu():
    while True:
        print("1. Agregar estudiante")
        print("2. Mostrar estudiantes")
        print("3. Mejor promedio")
        print("4. Buscar por nombre")
        print("5. Eliminar por nombre")
        print("6. Salir")
        opcion = input("Seleccione opción: ")
        if opcion == "1":
            agregar_estudiante()
        elif opcion == "2":
            mostrar_estudiantes()
        elif opcion == "3":
            mejor_promedio()
        elif opcion == "4":
            buscar_nombre()
        elif opcion == "5":
            eliminar_nombre()
        elif opcion == "6":
            break
        else:
            print("Opción no válida.\n")

if __name__ == "__main__":
    menu()