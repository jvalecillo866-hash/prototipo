def calcular_definitiva(notas):
    # Evita error si la lista está vacía
    if not notas: return 0.0
    return sum(notas) / len(notas)

def solicitar_nota_valida(mensaje):
    while True:
        try:
            entrada = input(mensaje)
            if entrada.lower() == 'x': return 'atras'
            
            nota = float(entrada)
            if 0 <= nota <= 20:
                return nota
            else:
                print(">> Error: La nota debe estar entre 0 y 20.")
        except ValueError:
            print(">> Error: Ingrese un número válido o 'x' para cancelar.")

def mostrar_estudiantes(lista_estudiantes, titulo="REPORTE GENERAL"):
    print("\n" + "="*95)
    print(f"{titulo:^95}")
    print("="*95)
    
    if not lista_estudiantes:
        print(f"{'No hay registros disponibles.':^95}")
    else:
        for est in lista_estudiantes:
            p = est['personal']
            print(f"C.I: {p['cedula']:<10} | Alumno: {p['nombre']} {p['apellido']:<20} | Año: {p['año']} | Turno: {p['turno']}")
            print(f"Ubicación: {p['ubicacion']:<15} | Fecha Reg: {p['fecha']}")
            print("-" * 30 + " NOTAS POR MATERIA " + "-" * 30)
            
            for mat, datos in est['materias'].items():
                n = datos['notas']
                print(f" > {mat:<15} | Notas: {n} | Definitiva: {datos['definitiva']:.2f}")
            print("-" * 95)
    print("="*95)

def gestionar_notas():
    PENSUM = [
        "Matemática", "Castellano", "Inglés", "Física", 
        "Química", "Biología", "Geografía", "Informática"
    ]
    estudiantes = []
    
    while True:
        print("\n" + "*"*45)
        print("   SISTEMA ESCOLAR - CONTROL DE NOTAS")
        print("*"*45)
        print("1. Registrar Estudiante")
        print("2. Ver Reporte de Notas")
        print("3. Buscar Estudiante (Cédula)")
        print("4. Editar Datos / Cargar Notas")
        print("5. Eliminar Estudiante")
        print("6. Salir")
        
        opcion = input("Seleccione opción: ")

        if opcion == "1":
            while True:
                print("\n--- REGISTRO ---")
                nombre = input("Nombre: ")
                apellido = input("Apellido: ")
                cedula = input("Cédula: ")
                ubicacion = input("Ubicación: ")
                fecha = input("Fecha: ")
                año = input("Año: ")
                turno = input("Turno (Mañana/Tarde): ")
                
                print(f"\n¿Confirmar registro? (S: Guardar / N: Repetir / X: Salir)")
                conf = input(">> ").upper()
                if conf == 'X': break
                if conf == 'N': continue
                
                materias_alumno = {m: {"notas": [0.0]*4, "definitiva": 0.0} for m in PENSUM}
                
                estudiantes.append({
                    "personal": {
                        "nombre": nombre, "apellido": apellido, "cedula": cedula,
                        "ubicacion": ubicacion, "fecha": fecha, "año": año, "turno": turno
                    },
                    "materias": materias_alumno
                })
                print("¡Registro Exitoso!")
                break

        elif opcion == "2":
            mostrar_estudiantes(estudiantes)

        elif opcion == "3":
            ci = input("Cédula a buscar: ")
            encontrado = [e for e in estudiantes if e['personal']['cedula'] == ci]
            mostrar_estudiantes(encontrado, "RESULTADO DE BÚSQUEDA")

        elif opcion == "4":
            ci = input("Cédula para editar: ")
            for est in estudiantes:
                if est['personal']['cedula'] == ci:
                    print("\n1. Datos Personales | 2. Cargar Notas")
                    sub = input("Opción: ")
                    if sub == "1":
                        print("1.Nombre|2.Apellido|3.Ubicación|4.Cédula|5.Año|6.Turno")
                        c = input("Campo: ")
                        if c=="1": est['personal']['nombre'] = input("Nuevo nombre: ")
                        elif c=="2": est['personal']['apellido'] = input("Nuevo apellido: ")
                        elif c=="3": est['personal']['ubicacion'] = input("Nueva ubicación: ")
                        elif c=="4": est['personal']['cedula'] = input("Nueva cédula: ")
                        elif c=="5": est['personal']['año'] = input("Nuevo año: ")
                        elif c=="6": est['personal']['turno'] = input("Nuevo turno: ")
                    elif sub == "2":
                        print("\nMATERIAS:")
                        for i, m in enumerate(PENSUM, 1):
                            print(f"{i}. {m}")
                        idx = int(input("Seleccione materia: ")) - 1
                        if 0 <= idx < len(PENSUM):
                            m_sel = PENSUM[idx]
                            nuevas = []
                            for k in range(1, 5):
                                n = solicitar_nota_valida(f"Nota {k}: ")
                                if n == 'atras': break
                                nuevas.append(n)
                            if len(nuevas) == 4:
                                est['materias'][m_sel]['notas'] = nuevas
                                est['materias'][m_sel]['definitiva'] = calcular_definitiva(nuevas)
                                print("Notas Actualizadas.")
                    break
            else: print("Cédula no encontrada.")

        elif opcion == "5":
            ci = input("Cédula a eliminar: ")
            estudiantes = [e for e in estudiantes if e['personal']['cedula'] != ci]
            print("Proceso completado.")

        elif opcion == "6":
            print("Saliendo..."); break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    gestionar_notas()