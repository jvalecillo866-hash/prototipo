def calcular_definitiva(notas):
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
            print(">> Error: Ingrese un número válido o 'x'.")

def mostrar_ficha_estudiante(est):
    p = est['personal']
    mats = est['materias']
    print("\n" + "╔" + "═"*78 + "╗")
    print(f"║{'FICHA COMPLETA DEL ESTUDIANTE':^78}║")
    print("╠" + "═"*78 + "╣")
    print(f"║ NOMBRE: {p['nombre'] + ' ' + p['apellido']:<35} CÉDULA: {p['cedula']:<25} ║")
    print(f"║ AÑO: {p['año']:<37} TURNO: {p['turno']:<26} ║")
    print(f"║ UBICACIÓN: {p['ubicacion']:<31} FECHA REG: {p['fecha']:<23} ║")
    print("╠" + "═"*78 + "╣")
    print(f"║ {'MATERIA':<18} | {'NOTA 1':<6} | {'NOTA 2':<6} | {'NOTA 3':<6} | {'NOTA 4':<6} | {'DEF.':<5} ║")
    print("╟" + "─"*78 + "╢")
    for nombre_mat, datos in mats.items():
        n = datos['notas']
        print(f"║ {nombre_mat:<18} | {n[0]:<6.1f} | {n[1]:<6.1f} | {n[2]:<6.1f} | {n[3]:<6.1f} | {datos['definitiva']:>5.2f} ║")
    print("╚" + "═"*78 + "╝")

def gestionar_notas():
    PENSUM = ["Matemática", "Castellano", "Inglés", "Física", "Química", "Biología", "Geografía", "Informática"]
    estudiantes = []
    
    while True:
        print("\n" + "█"*40)
        print("  SISTEMA ACADÉMICO - BARTOLINA SISA")
        print("█"*40)
        print("1. Registrar Estudiante")
        print("2. Ver Listado General")
        print("3. Buscar y Ver Ficha de Estudiante")
        print("4. Editar Datos / Gestionar Notas")
        print("5. Eliminar Estudiante")
        print("6. Salir")
        
        opcion = input("\nSeleccione opción: ")

        if opcion == "1":
            while True:
                print("\n--- REGISTRO NUEVO ---")
                nombre = input("Nombre: "); apellido = input("Apellido: "); cedula = input("Cédula: ")
                ubicacion = input("Ubicación: "); fecha = input("Fecha: "); año = input("Año: "); turno = input("Turno: ")
                print(f"\n¿Confirmar registro? (S: Guardar / N: Repetir / X: Salir)")
                conf = input(">> ").upper()
                if conf == 'X': break
                if conf == 'N': continue
                materias_alumno = {m: {"notas": [0.0]*4, "definitiva": 0.0} for m in PENSUM}
                estudiantes.append({
                    "personal": {"nombre": nombre, "apellido": apellido, "cedula": cedula, "ubicacion": ubicacion, "fecha": fecha, "año": año, "turno": turno},
                    "materias": materias_alumno
                })
                print("\n[OK] Registro guardado.")
                break

        elif opcion == "2":
            if not estudiantes: print("\nNo hay registros.")
            else: 
                for est in estudiantes: mostrar_ficha_estudiante(est)

        elif opcion == "3":
            ci = input("\nCédula a consultar: ")
            encontrado = False
            for est in estudiantes:
                if est['personal']['cedula'] == ci:
                    mostrar_ficha_estudiante(est); encontrado = True; break
            if not encontrado: print(">> No encontrado.")

        elif opcion == "4":
            ci = input("\nCédula para editar: ")
            for est in estudiantes:
                if est['personal']['cedula'] == ci:
                    while True: # Bucle de menú de edición (Personal vs Notas)
                        print(f"\nGESTIÓN DE: {est['personal']['nombre'].upper()}")
                        print("1. Editar Información Personal")
                        print("2. Gestionar Notas de Materias")
                        print("3. Volver al Menú Principal")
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
                            while True: # Bucle de SELECCIÓN DE MATERIAS (No sale hasta que el usuario quiera)
                                print("\n--- SELECCIÓN DE MATERIA ---")
                                for i, m in enumerate(PENSUM, 1): print(f"{i}. {m}")
                                print("9. Volver a opciones de edición")
                                
                                try:
                                    idx_in = int(input("Seleccione materia (1-8) o 9 para volver: "))
                                    if idx_in == 9: break # Rompe el bucle de materias y vuelve al sub-menú
                                    
                                    idx = idx_in - 1
                                    if 0 <= idx < len(PENSUM):
                                        m_sel = PENSUM[idx]
                                        while True: # Bucle de edición de NOTAS dentro de la materia
                                            print(f"\n>>> MATERIA: {m_sel.upper()}")
                                            print(f"Notas actuales: {est['materias'][m_sel]['notas']}")
                                            print("1. Editar una nota específica")
                                            print("2. Editar TODAS las notas")
                                            print("3. Finalizar esta materia (Volver al listado)")
                                            
                                            modo = input("Seleccione modo: ")
                                            if modo == "1":
                                                n_idx = int(input("¿Nota a editar? (1-4): ")) - 1
                                                if 0 <= n_idx <= 3:
                                                    nueva_n = solicitar_nota_valida(f"Nueva Nota {n_idx + 1}: ")
                                                    if nueva_n != 'atras':
                                                        est['materias'][m_sel]['notas'][n_idx] = nueva_n
                                                        est['materias'][m_sel]['definitiva'] = calcular_definitiva(est['materias'][m_sel]['notas'])
                                                else: print(">> Posición inválida.")
                                            elif modo == "2":
                                                nuevas = []
                                                for k in range(1, 5):
                                                    n = solicitar_nota_valida(f"Nota {k}: ")
                                                    if n == 'atras': break
                                                    nuevas.append(n)
                                                if len(nuevas) == 4:
                                                    est['materias'][m_sel]['notas'] = nuevas
                                                    est['materias'][m_sel]['definitiva'] = calcular_definitiva(nuevas)
                                            elif modo == "3":
                                                break # Solo rompe este bucle y vuelve al listado de materias
                                except ValueError: print(">> Error de entrada.")
                        
                        elif sub == "3":
                            break # Rompe el menú de edición y vuelve al inicio del programa
                    break
            else: print(">> Cédula no encontrada.")

        elif opcion == "5":
            ci = input("\nCédula a eliminar: ")
            estudiantes = [e for e in estudiantes if e['personal']['cedula'] != ci]
            print(">> Proceso finalizado.")

        elif opcion == "6":
            print("Saliendo del sistema..."); break

if __name__ == "__main__":
    gestionar_notas()