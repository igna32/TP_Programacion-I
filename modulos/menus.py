from modulos.funciones import es_un_numero, validar_rango
from modulos.tablas import crear_tabla, modificar_tablas, mostrar_tablas
from modulos.estadistica import calcular_estadisticas
from modulos.archivos import guardar_usuarios, cargar_usuarios, guardar_proyectos, cargar_proyectos

def ejecutar_menu_principal(proyectos: dict) -> bool:
    """
    Controla el bucle principal de gestión de proyectos (crear, seleccionar, listar) una vez iniciada la sesión.

    Parámetros:
        proyectos (dict): Diccionario maestro donde cada clave es el nombre de un proyecto y su valor es una lista de tablas.

    Retorna:
        bool: False cuando el usuario elige cerrar sesión.
    """
    sesion = True

    while sesion:
        print("\n///// MENU PRINCIPAL (PROYECTOS) /////")
        print("1. Crear nuevo proyecto y entrar")
        print("2. Entrar a un proyecto existente")
        print("3. Ver todos los proyectos")
        print("4. Cerrar sesión")
        print("//////////////////////////////////////")

        entrada_menu = input("Seleccione una opción del menú: ")

        if not es_un_numero(entrada_menu) or not validar_rango(int(entrada_menu), 1, 4):
            print("Opción no válida. Ingrese un número entre 1 y 4.")

        else:
            opcion_menu = int(entrada_menu)

            if opcion_menu == 1:
                nombre_proy = input("Ingrese el nombre del nuevo proyecto: ")

                if len(nombre_proy) == 0:
                    print("El nombre del proyecto no puede estar vacío.")
                elif nombre_proy in proyectos:
                    print("Ya existe un proyecto con ese nombre.")
                else:
                    proyectos[nombre_proy] = []
                    guardar_proyectos(proyectos)
                    print(f"Proyecto '{nombre_proy}' creado con éxito.")
                    menu_dentro_de_proyecto(proyectos, nombre_proy)

            elif opcion_menu == 2:
                if len(proyectos) == 0:
                    print("No hay proyectos creados todavía.")
                else:
                    nombres_proyectos = list(proyectos.keys())
                    print("\n--- PROYECTOS DISPONIBLES ---")
                    for i in range(len(nombres_proyectos)):
                        clave = nombres_proyectos[i]
                        print(f"{i + 1}. {clave} ({len(proyectos[clave])} tabla/s)")

                    entrada_sel = input(f"Seleccione el proyecto al que desea entrar (1 a {len(nombres_proyectos)}): ")
                    if es_un_numero(entrada_sel) and validar_rango(int(entrada_sel), 1, len(nombres_proyectos)):
                        proyecto_elegido = nombres_proyectos[int(entrada_sel) - 1]
                        menu_dentro_de_proyecto(proyectos, proyecto_elegido)
                    else:
                        print("Error: selección inválida.")

            elif opcion_menu == 3:
                if len(proyectos) == 0:
                    print("No hay proyectos creados todavía.")
                else:
                    print("\n--- LISTADO DE PROYECTOS ---")
                    for clave in proyectos:
                        print(f"- {clave}: {len(proyectos[clave])} tabla(s)")

            elif opcion_menu == 4:
                guardar_proyectos(proyectos)
                print("Sesión cerrada con éxito.")
                sesion = False

    return sesion

def menu_dentro_de_proyecto(proyectos: dict, nombre_proyecto: str):
    """
    Despliega el submenú de operaciones sobre las tablas del proyecto seleccionado (crear, editar, mostrar y calcular estadísticas) y persiste los cambios en CSV.

    Parámetros:
        proyectos (dict): Diccionario general de proyectos (modificado por referencia).
        nombre_proyecto (str): Clave del proyecto actualmente activo.

    Retorna:
        None: Opera modificando la estructura recibida por referencia y guardando en archivo.
    """
    en_proyecto = True

    while en_proyecto:
        print(f"\n==========================================")
        print(f"   PROYECTO ACTIVO: {nombre_proyecto}")
        print(f"==========================================")
        print("1. Tablas (Crear nueva tabla)")
        print("2. Variables (Modificar tabla / filas / columnas)")
        print("3. Mostrar tablas del proyecto")
        print("4. Estadística")
        print("5. Volver al menú de proyectos")
        print("------------------------------------------")

        entrada = input("Seleccione una opción (1 a 5): ")

        if not es_un_numero(entrada) or not validar_rango(int(entrada), 1, 5):
            print("Error: ingrese una opción válida entre 1 y 5.")

        else:
            opcion = int(entrada)

            if opcion == 1:
                tabla = crear_tabla()
                proyectos[nombre_proyecto] += [tabla]
                guardar_proyectos(proyectos)
                print("Tabla creada y guardada en el proyecto.")

            elif opcion == 2:
                modificar_tablas(proyectos[nombre_proyecto])
                guardar_proyectos(proyectos)

            elif opcion == 3:
                mostrar_tablas(proyectos[nombre_proyecto])

            elif opcion == 4:
                calcular_estadisticas(proyectos[nombre_proyecto])

            elif opcion == 5:
                guardar_proyectos(proyectos)
                en_proyecto = False

def iniciar_sesion(usuarios_registrados: list) -> bool:
    """
    Gestiona el acceso al sistema solicitando usuario y contraseña con un límite máximo de 3 intentos fallidos.

    Parámetros:
        usuarios_registrados (list): Lista de pares [usuario, contraseña] habilitados.

    Retorna:
        bool: True si las credenciales coinciden dentro de los intentos permitidos; False si se agotan los 3 intentos.
    """
    intentos = 0
    max_intentos = 3
    sesion_iniciada = False

    while intentos < max_intentos and not sesion_iniciada:
        print(f"\n--- Inicio de sesión (Intento {intentos + 1} de {max_intentos}) ---")

        verificacion_usuario = input("USUARIO: ")
        verificacion_contrasenia = input("CONTRASEÑA: ")

        usuario_encontrado = False

        for i in range(len(usuarios_registrados)):
            if usuarios_registrados[i][0] == verificacion_usuario and usuarios_registrados[i][1] == verificacion_contrasenia:
                usuario_encontrado = True

        if usuario_encontrado:
            sesion_iniciada = True
        
        else:
            intentos += 1
            if intentos < max_intentos:
                print(f"Usuario o contraseña incorrectos. Te quedan {max_intentos - intentos} intento(s).")
            else:
                print("Ha superado el límite máximo de 3 intentos fallidos.")

    return sesion_iniciada


def registrar_usuario(usuarios_registrados: list):
    """
    Valida que el usuario y la contraseña no estén vacíos ni duplicados, agrega el nuevo registro a la lista y actualiza el archivo CSV.

    Parámetros:
        usuarios_registrados (list): Lista de usuarios existentes (mutada por referencia).

    Retorna:
        None: Actualiza la lista en memoria y persiste en disco.
    """
    print("\n--- Registro de usuario ---")

    nuevo_usuario = input("Cree su nombre de usuario: ")
    nueva_contra = input("Cree su contraseña: ")

    if len(nuevo_usuario) > 0 and len(nueva_contra) > 0:
        usuario_existente = False

        for i in range(len(usuarios_registrados)):
            if usuarios_registrados[i][0] == nuevo_usuario:
                usuario_existente = True

        if usuario_existente:
            print("Ese nombre de usuario ya está registrado.")

        elif not usuario_existente:
            nuevo_registro = [nuevo_usuario, nueva_contra]
            usuarios_registrados += [nuevo_registro]
            guardar_usuarios(usuarios_registrados)
            print("¡Usuario registrado exitosamente!")
    else:
        print("El usuario o la contraseña no pueden estar vacíos.")


        