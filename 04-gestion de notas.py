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
            while True: # Bucle de registro principal
                print("\n--- PASO 1: INFORMACIÓN PERSONAL ---")
                nombre = input("Nombre: ")
                apellido = input("Apellido: ")
                cedula = input("Cédula: ")
                ubicacion = input("Ubicación: ")
                fecha = input("Fecha (DD/MM/AAAA): ")
                
                print(f"\n¿Datos personales correctos? (S: Continuar / N: Repetir / X: Salir al menú)")
                confirmar = input("Selección: ").upper()
                
                if confirmar == 'X': break
                if confirmar == 'N': continue
                
                # Si llega aquí, es porque los datos personales están bien
                print("\n--- PASO 2: INFORMACIÓN ACADÉMICA ---")
                materia = input("Materia: ")
                año = input("Año que cursa: ")
                turno = input("Turno (Mañana/Tarde): ")
                
                notas = []
                for k in range(1, 5):
                    nota = solicitar_nota_valida(f"Nota{k}: ")
                    notas.append(nota)
                
                print(f"\n¿Datos académicos correctos? (S: Guardar Todo / N: Volver a este paso / R: Volver al Paso 1)")
                confirmar_ac = input("Selección: ").upper()
                
                if confirmar_ac == 'R': continue # Regresa al inicio del "while True" del registro
                if confirmar_ac == 'N': 
                    # Lógica simple para repetir solo el paso 2: (puedes usar otro while interno aquí si lo deseas)
                    print("Repitiendo Paso 2...")
                    continue 

                # Guardado final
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
                print("\n¡Registro completado y guardado!")
                break # Sale del bucle de registro al menú principal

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
            if not encontrado: print("No se encontró la cédula.")

        elif opcion == "4":
            ced = input("Cédula a editar: ")
            for est in estudiantes:
                if est['personal']['cedula'] == ced:
                    print("\n1.Info Personal | 2.Info Académica")
                    sub = input("Opción: ")
                    if sub == "1":
                        print("1.Nombre|2.Apellido|3.Ubicación|4.Cédula")
                        c = input("Campo: ")
                        if c=="1": est['personal']['nombre'] = input("Nuevo nombre: ")
                        elif c=="2": est['personal']['apellido'] = input("Nuevo apellido: ")
                        elif c=="3": est['personal']['ubicacion'] = input("Nueva ubicación: ")
                        elif c=="4": est['personal']['cedula'] = input("Nueva cédula: ")
                    elif sub == "2":
                        print("1.Materia|2.Año|3.Turno|4.Notas")
                        c = input("Campo: ")
                        if c=="1": est['academico']['materia'] = input("Materia: ")
                        elif c=="2": est['academico']['año'] = input("Año: ")
                        elif c=="3": est['academico']['turno'] = input("Turno: ")
                        elif c=="4":
                            n = [solicitar_nota_valida(f"Nota{k}: ") for k in range(1, 5)]
                            est['academico']['notas'] = n
                            est['academico']['definitiva'] = calcular_definitiva(n)
                    print("Actualizado.")
                    break

        elif opcion == "5":
            ced = input("Cédula a eliminar: ")
            estudiantes = [e for e in estudiantes if e['personal']['cedula'] != ced]
            print("Operación realizada.")

        elif opcion == "6":
            mat = input("Materia: ")
            filtrados = [e for e in estudiantes if e['academico']['materia'].lower() == mat.lower()]
            mostrar_estudiantes(filtrados, f"FILTRO: {mat.upper()}")

        elif opcion == "7":
            print("Saliendo...")
            break

if __name__ == "__main__":
    gestionar_notas()