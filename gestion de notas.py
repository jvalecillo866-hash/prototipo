def calcular_definitiva(notas):
    return sum(notas) / len(notas)

def solicitar_nota_valida(mensaje):
    """Función para asegurar que la nota esté entre 0 y 20."""
    while True:
        try:
            nota = float(input(mensaje))
            if 0 <= nota <= 20:
                return nota
            else:
                print("Error: La nota debe estar en el rango de 0 a 20.")
        except ValueError:
            print("Error: Por favor, ingrese un número válido.")

def mostrar_estudiantes(lista_estudiantes):
    print("\n" + "="*40)
    print("      LISTA DE REGISTROS ACADÉMICOS")
    print("="*40)
    if not lista_estudiantes:
        print("No hay datos registrados aún.")
    for i, est in enumerate(lista_estudiantes):
        print(f"ID: {i} | Estudiante: {est['nombre']}")
        print(f"   Notas: {est['notas']} | Definitiva: {est['definitiva']:.2f}")
    print("-" * 40)

def gestionar_notas():
    estudiantes = []
    
    while True:
        print("\n--- MENÚ DE GESTIÓN DE NOTAS ---")
        print("1. Registrar estudiante y 4 notas")
        print("2. Ver reporte de notas")
        print("3. Editar notas de un registro")
        print("4. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre del estudiante: ")
            notas = []
            for k in range(1, 5):
                # Usamos la nueva función de validación
                nota = solicitar_nota_valida(f"Ingrese la nota {k} (0-20): ")
                notas.append(nota)
            
            definitiva = calcular_definitiva(notas)
            estudiantes.append({
                "nombre": nombre,
                "notas": notas,
                "definitiva": definitiva
            })
            print(f"\n¡Éxito! {nombre} ha sido registrado.")

        elif opcion == "2":
            mostrar_estudiantes(estudiantes)

        elif opcion == "3":
            if not estudiantes:
                print("No hay registros para editar.")
                continue
            
            mostrar_estudiantes(estudiantes)
            try:
                indice = int(input("Ingrese el ID del estudiante a editar: "))
                
                if 0 <= indice < len(estudiantes):
                    print(f"\nEditando notas de: {estudiantes[indice]['nombre']}")
                    nuevas_notas = []
                    for k in range(1, 5):
                        # También validamos aquí al editar
                        nota = solicitar_nota_valida(f"Ingrese nueva nota {k} (0-20): ")
                        nuevas_notas.append(nota)
                    
                    estudiantes[indice]['notas'] = nuevas_notas
                    estudiantes[indice]['definitiva'] = calcular_definitiva(nuevas_notas)
                    print("Actualización completada correctamente.")
                else:
                    print("ID no encontrado.")
            except ValueError:
                print("Error: Debe ingresar un número para el ID.")

        elif opcion == "4":
            print("Cerrando el prototipo...")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    gestionar_notas()