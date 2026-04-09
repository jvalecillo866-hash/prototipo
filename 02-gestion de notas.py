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

def mostrar_estudiantes(lista_estudiantes, titulo="REPORTE GENERAL"):
    print("\n" + "="*75)
    print(f"      {titulo}")
    print("="*75)
    print(f"{'CÉDULA':<12} | {'ESTUDIANTE':<18} | {'MATERIA':<15} | {'DEF.'}")
    print("-" * 75)
    if not lista_estudiantes:
        print("No hay registros coincidentes.")
    else:
        for est in lista_estudiantes:
            print(f"{est['cedula']:<12} | {est['nombre']:<18} | {est['materia']:<15} | {est['definitiva']:.2f}")
    print("="*75)

def gestionar_notas():
    estudiantes = []
    
    while True:
        print("\n--- SISTEMA DE CONTROL DE ESTUDIANTES ---")
        print("1. Registrar Estudiante y Notas")
        print("2. Ver Reporte General")
        print("3. Buscar Estudiante por Cédula")
        print("4. Editar Registro")
        print("5. Eliminar Estudiante")
        print("6. Ver Reporte por Materia (Filtro)")
        print("7. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            cedula = input("Ingrese la Cédula: ")
            nombre = input("Nombre del estudiante: ")
            materia = input("Materia: ")
            notas = []
            for k in range(1, 5):
                nota = solicitar_nota_valida(f"Nota {k} (0-20): ")
                notas.append(nota)
            
            estudiantes.append({
                "cedula": cedula, "nombre": nombre, "materia": materia,
                "notas": notas, "definitiva": calcular_definitiva(notas)
            })
            print(f"\n¡Registro de {nombre} guardado!")

        elif opcion == "2":
            mostrar_estudiantes(estudiantes)

        elif opcion == "3":
            busqueda = input("Ingrese la Cédula a buscar: ")
            encontrado = False
            for est in estudiantes:
                if est['cedula'] == busqueda:
                    print(f"\nResultado: {est['nombre']} | {est['materia']} | Definitiva: {est['definitiva']:.2f}")
                    print(f"Notas individuales: {est['notas']}")
                    encontrado = True
                    break
            if not encontrado:
                print("No se encontró ningún estudiante con esa cédula.")

        elif opcion == "4":
            busqueda = input("Cédula a editar: ")
            encontrado = False
            for est in estudiantes:
                if est['cedula'] == busqueda:
                    print(f"Editando a: {est['nombre']}")
                    est['materia'] = input(f"Nueva Materia [{est['materia']}]: ") or est['materia']
                    est['notas'] = [solicitar_nota_valida(f"Nueva nota {k}: ") for k in range(1, 5)]
                    est['definitiva'] = calcular_definitiva(est['notas'])
                    print("Actualizado correctamente.")
                    encontrado = True
                    break
            if not encontrado:
                print("Cédula no encontrada.")

        elif opcion == "5":
            busqueda = input("Cédula a eliminar: ")
            largo_inicial = len(estudiantes)
            estudiantes = [e for e in estudiantes if e['cedula'] != busqueda]
            if len(estudiantes) < largo_inicial:
                print("Estudiante eliminado.")
            else:
                print("No se encontró la cédula.")

        elif opcion == "6":
            materia_buscada = input("Materia para filtrar: ")
            filtrados = [e for e in estudiantes if e['materia'].lower() == materia_buscada.lower()]
            if filtrados:
                mostrar_estudiantes(filtrados, f"REPORTE: {materia_buscada.upper()}")
            else:
                print(f"No hay alumnos en {materia_buscada}.")

        elif opcion == "7":
            print("Saliendo...")
            break
        else:
            print("Opción no válida.")

# ESTA PARTE ES VITAL: Es la que arranca el programa
if __name__ == "__main__":
    gestionar_notas()