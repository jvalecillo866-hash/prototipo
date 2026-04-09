def calcular_definitiva(notas):
    return sum(notas) / len(notas)

def solicitar_nota_valida(mensaje):
    while True:
        try:
            nota = float(input(mensaje))
            if 0 <= nota <= 20:
                return nota
            else:
                print("Error: El rango es de 0 a 20.")
        except ValueError:
            print("Error: Ingrese un número válido.")

def mostrar_estudiantes(lista_estudiantes, titulo="REPORTE GENERAL"):
    print("\n" + "="*85)
    print(f"      {titulo}")
    print("="*85)
    if not lista_estudiantes:
        print("No hay registros disponibles.")
    else:
        for est in lista_estudiantes:
            p = est['personal']
            a = est['academico']
            print(f"C.I: {p['cedula']} | Alumno: {p['nombre']} {p['apellido']}")
            print(f"   Ubicación: {p['ubicacion']} | Fecha Reg: {p['fecha']}")
            print(f"   Materia: {a['materia']} | Año: {a['año']} | Turno: {a['turno']}")
            print(f"   Notas: {a['notas']} | Definitiva: {a['definitiva']:.2f}")
            print("-" * 85)
    print("="*85)

def gestionar_notas():
    estudiantes = []
    
    while True:
        print("\n--- SISTEMA INTEGRAL DE CONTROL ESCOLAR ---")
        print("1. Registrar Nuevo Estudiante")
        print("2. Ver Listado Completo")
        print("3. Buscar por Cédula")
        print("4. Editar (Personal o Académico)")
        print("5. Eliminar Registro")
        print("6. Reporte por Materia")
        print("7. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            # Información Personal
            nombre = input("Nombre: ")
            apellido = input("Apellido: ")
            cedula = input("Cédula: ")
            ubicacion = input("Ubicación: ")
            fecha = input("Fecha (DD/MM/AAAA): ")
            
            # Información Académica
            materia = input("Materia: ")
            año = input("Año que cursa: ")
            turno = input("Turno (Mañana/Tarde): ")
            
            notas = []
            for k in range(1, 5):
                nota = solicitar_nota_valida(f"Nota{k}: ")
                notas.append(nota)
            
            estudiantes.append({
                "personal": {
                    "nombre": nombre, "apellido": apellido, "cedula": cedula,
                    "ubicacion": ubicacion, "fecha": fecha
                },
                "academico": {
                    "materia": materia, "año": año, "turno": turno,
                    "notas": notas, "definitiva": calcular_definitiva(notas)
                }
            })
            print("\n¡Registro guardado exitosamente!")

        elif opcion == "2":
            mostrar_estudiantes(estudiantes)

        elif opcion == "3":
            busqueda = input("Ingrese Cédula a buscar: ")
            encontrado = False
            for est in estudiantes:
                if est['personal']['cedula'] == busqueda:
                    mostrar_estudiantes([est], "ESTUDIANTE ENCONTRADO")
                    encontrado = True
                    break
            if not encontrado:
                print("No se encontró la cédula.")

        elif opcion == "4":
            ced = input("Cédula del registro a editar: ")
            for est in estudiantes:
                if est['personal']['cedula'] == ced:
                    print("\n¿Qué desea editar?")
                    print("1. Información Personal")
                    print("2. Información Académica")
                    sub_opc = input("Opción: ")
                    
                    if sub_opc == "1":
                        print("1.Nombre|2.Apellido|3.Ubicación|4.Cédula")
                        campo = input("Campo: ")
                        if campo == "1": est['personal']['nombre'] = input("Nuevo nombre: ")
                        elif campo == "2": est['personal']['apellido'] = input("Nuevo apellido: ")
                        elif campo == "3": est['personal']['ubicacion'] = input("Nueva ubicación: ")
                        elif campo == "4": est['personal']['cedula'] = input("Nueva cédula: ")
                    
                    elif sub_opc == "2":
                        print("1.Materia|2.Año|3.Turno|4.Notas")
                        campo = input("Campo: ")
                        if campo == "1": est['academico']['materia'] = input("Nueva materia: ")
                        elif campo == "2": est['academico']['año'] = input("Nuevo año: ")
                        elif campo == "3": est['academico']['turno'] = input("Nuevo turno: ")
                        elif campo == "4":
                            nuevas = [solicitar_nota_valida(f"Nota{k}: ") for k in range(1, 5)]
                            est['academico']['notas'] = nuevas
                            est['academico']['definitiva'] = calcular_definitiva(nuevas)
                    print("Actualizado.")
                    break
            else: print("Cédula no encontrada.")

        elif opcion == "5":
            ced = input("Cédula a eliminar: ")
            inicial = len(estudiantes)
            estudiantes = [e for e in estudiantes if e['personal']['cedula'] != ced]
            if len(estudiantes) < inicial:
                print("Registro eliminado.")
            else:
                print("No se encontró la cédula.")

        elif opcion == "6":
            mat = input("Materia para filtrar: ")
            filtrados = [e for e in estudiantes if e['academico']['materia'].lower() == mat.lower()]
            mostrar_estudiantes(filtrados, f"FILTRO MATERIA: {mat.upper()}")

        elif opcion == "7":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    gestionar_notas()