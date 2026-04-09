def calcular_definitiva(notas):
    return sum(notas) / len(notas)

def solicitar_nota_valida(mensaje):
    while True:
        try:
            nota = float(input(mensaje))
            if 0 <= nota <= 20:
                return nota
            else:
                print("Error: La nota debe estar entre 0 y 20.")
        except ValueError:
            print("Error: Ingrese un número válido.")

def mostrar_estudiantes(lista_estudiantes):
    print("\n" + "="*50)
    print(f"{'ID':<4} | {'ESTUDIANTE':<15} | {'MATERIA':<12} | {'DEF.'}")
    print("-" * 50)
    if not lista_estudiantes:
        print("No hay registros disponibles.")
    for i, est in enumerate(lista_estudiantes):
        print(f"{i:<4} | {est['nombre']:<15} | {est['materia']:<12} | {est['definitiva']:.2f}")
    print("="*50)

def gestionar_notas():
    estudiantes = []
    
    while True:
        print("\n--- SISTEMA ACADÉMICO ---")
        print("1. Registrar Notas (Nueva Materia/Alumno)")
        print("2. Ver Reporte General")
        print("3. Editar Materia o Notas")
        print("4. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre del estudiante: ")
            materia = input("Nombre de la materia (ej. Programación, Matemática): ")
            notas = []
            print(f"--- Ingresando notas para {materia} ---")
            for k in range(1, 5):
                nota = solicitar_nota_valida(f"Nota {k}: ")
                notas.append(nota)
            
            estudiantes.append({
                "nombre": nombre,
                "materia": materia,
                "notas": notas,
                "definitiva": calcular_definitiva(notas)
            })
            print(f"\n¡Registro guardado exitosamente!")

        elif opcion == "2":
            mostrar_estudiantes(estudiantes)

        elif opcion == "3":
            if not estudiantes:
                print("No hay datos para editar.")
                continue
            
            mostrar_estudiantes(estudiantes)
            try:
                indice = int(input("Ingrese el ID del registro a editar: "))
                if 0 <= indice < len(estudiantes):
                    print(f"\nEditando: {estudiantes[indice]['nombre']} en {estudiantes[indice]['materia']}")
                    
                    # Opción de cambiar el nombre de la materia también
                    cambiar_m = input("¿Desea cambiar el nombre de la materia? (s/n): ")
                    if cambiar_m.lower() == 's':
                        estudiantes[indice]['materia'] = input("Nuevo nombre de materia: ")
                    
                    nuevas_notas = []
                    for k in range(1, 5):
                        nota = solicitar_nota_valida(f"Nueva nota {k}: ")
                        nuevas_notas.append(nota)
                    
                    estudiantes[indice]['notas'] = nuevas_notas
                    estudiantes[indice]['definitiva'] = calcular_definitiva(nuevas_notas)
                    print("Registro actualizado.")
                else:
                    print("ID no válido.")
            except ValueError:
                print("Error: Entrada no válida.")

        elif opcion == "4":
            print("Saliendo...")
            break

if __name__ == "__main__":
    gestionar_notas()