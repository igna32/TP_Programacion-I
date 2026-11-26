from modulos.funciones import es_un_numero, validar_rango


def crear_tabla() -> list:
    """
    Solicita por consola el nombre de la tabla, cantidad y nombres de columnas, y carga fila por fila los datos convirtiendo valores numéricos a int.

    Parámetros:
        Ninguno.

    Retorna:
        list: Estructura de tabla de 3 elementos con formato [nombre_tabla, columnas, matriz].
    """
    print("\n--- CREACIÓN DE NUEVA TABLA ---")

    nombre_tabla = input("Ingrese el nombre de la tabla: ")

    while len(nombre_tabla) == 0:
        print("El nombre no puede estar vacío.")
        nombre_tabla = input("Ingrese el nombre de la tabla: ")

    cant_col_valida = False
    while cant_col_valida == False:
        cant_col_str = input("Ingrese la cantidad de columnas: ")
        if es_un_numero(cant_col_str) and int(cant_col_str) > 0:
            cant_columnas = int(cant_col_str)
            cant_col_valida = True
        else:
            print("Error: ingrese un número entero mayor a 0: ")

    columnas = []

    for i in range(cant_columnas):

        nombre_col = input(f"Ingrese el nombre de la columna {i + 1}: ")

        while len(nombre_col) == 0:
            print("El nombre no puede estar vacío.")
            nombre_col = input(f"Ingrese el nombre de la columna {i + 1}: ")

        columnas += [nombre_col]

    cant_filas_valida = False
    while cant_filas_valida == False:
        cant_filas_str = input("Ingrese la cantidad de filas a cargar: ")
        if es_un_numero(cant_filas_str) and int(cant_filas_str) >= 0:
            cant_filas = int(cant_filas_str)
            cant_filas_valida = True
        else:
            print("Error: ingrese un número entero mayor o igual a 0: ")

    matriz = []

    for i in range(cant_filas):

        print(f"\n--- Carga de fila {i + 1} ---")

        nueva_fila = []

        for j in range(cant_columnas):

            dato = input(f"Ingrese dato para '{columnas[j]}': ")

            if es_un_numero(dato):
                nueva_fila += [int(dato)]
            else:
                nueva_fila += [dato]

        matriz += [nueva_fila]

    tabla_creada = [nombre_tabla, columnas, matriz]

    return tabla_creada


def mostrar_tablas(tablas_creadas: list):
    """
    Imprime por consola de forma tabulada (separada por '|') todas las tablas disponibles con sus encabezados y filas de datos.

    Parámetros:
        tablas_creadas (list): Lista de tablas pertenecientes al proyecto activo.

    Retorna:
        None: Solo realiza salida por pantalla.
    """
    if len(tablas_creadas) == 0:
        print("Todavía no hay tablas creadas.")

    else:

        for i in range(len(tablas_creadas)):

            tabla_actual = tablas_creadas[i]
            nombre = tabla_actual[0]
            columnas = tabla_actual[1]
            matriz = tabla_actual[2]

            print(f"\nTabla: {nombre}")

            linea_columnas = ""
            for k in range(len(columnas)):
                linea_columnas += str(columnas[k])
                if k < len(columnas) - 1:
                    linea_columnas += " | "
            print(linea_columnas)

            for j in range(len(matriz)):
                linea_fila = ""
                fila = matriz[j]
                for k in range(len(fila)):
                    linea_fila += str(fila[k])
                    if k < len(fila) - 1:
                        linea_fila += " | "
                print(linea_fila)



def seleccionar_tabla(tablas_creadas: list, mensaje: str) -> int:
    """
    Muestra un listado numerado de las tablas disponibles y valida la selección del usuario dentro del rango permitido.

    Parámetros:
        tablas_creadas (list): Lista de tablas disponibles para elegir.
        mensaje (str): Título o consigna contextual a mostrar en el encabezado de selección.

    Retorna:
        int: Índice base 0 de la tabla seleccionada dentro de tablas_creadas.
    """
    print(f"\n--- {mensaje} ---")

    for i in range(len(tablas_creadas)):
        print(f"{i + 1}. {tablas_creadas[i][0]}")

    tabla_validada = False
    while not tabla_validada:
        entrada_tabla = input("Seleccione el numero de la tabla: ")

        if es_un_numero(entrada_tabla) and validar_rango(int(entrada_tabla), 1, len(tablas_creadas)):
            indice_tabla = int(entrada_tabla) - 1
            tabla_validada = True
        else:
            print("Error, ingrese una opcion valida: ")

    return indice_tabla


def modificar_celda(tabla: list):
    """
    Permite seleccionar una fila y una columna específica de una tabla para reemplazar su valor actual manteniendo el tipado numérico o textual.

    Parámetros:
        tabla (list): Tabla individual [nombre, columnas, matriz] cuya matriz será mutada por referencia.

    Retorna:
        None: Modifica la celda directamente sobre la matriz recibida.
    """
    columnas = tabla[1]
    matriz = tabla[2]

    if len(matriz) == 0:
        print("La tabla seleccionada no tiene filas para modificar")

    else:
        print(f"\n Modificando la tabla {tabla[0]}")
        print(f"La tabla tiene {len(matriz)} filas")

        fila_validada = False
        while fila_validada == False:
            entrada_fila = input(f"Seleccione el numero de la fila a modificar: ")

            if es_un_numero(entrada_fila) and validar_rango(int(entrada_fila), 1, len(matriz)):
                j = int(entrada_fila) - 1
                fila_validada = True

            else:
                print("Error, ingrese una fila valida: ")

        print(f"\n Columnas disponibles: ")

        for k in range(len(columnas)):
            print(f"{k + 1}. {columnas[k]}")

        columna_validada = False
        while columna_validada == False:
            entrada_columna = input(f"Seleccione la columna a modificar (1 - {len(columnas)})")
            if es_un_numero(entrada_columna) and validar_rango(int(entrada_columna), 1, len(columnas)):
                k = int(entrada_columna) - 1
                columna_validada = True

            else:
                print("Error, ingrese una columna valida: ")

        valor_actual = matriz[j][k]

        print(f"\n Valor Actual en la fila {j + 1}, Columna {columnas[k]} : {valor_actual} ")

        nuevo_dato = input("Ingrese el nuevo valor de la celda: ")

        if es_un_numero(nuevo_dato):
            matriz[j][k] = int(nuevo_dato)
        else:
            matriz[j][k] = nuevo_dato

        print("El dato fue modificado")


def agregar_fila(tabla: list):
    """
    Solicita un dato para cada columna existente de la tabla y añade la nueva fila al final de la matriz.

    Parámetros:
        tabla (list): Tabla individual [nombre, columnas, matriz] (mutada por referencia).

    Retorna:
        None: Agrega la sublista de fila directamente en tabla[2].
    """
    columnas = tabla[1]
    matriz = tabla[2]

    nueva_fila = []

    for j in range(len(columnas)):
        dato = input(f"Ingrese dato para la columna {columnas[j]}")

        if es_un_numero(dato):
            nueva_fila += [int(dato)]
        else:
            nueva_fila += [dato]

    matriz += [nueva_fila]
    print(f"Fila agregada correctamente")

def agregar_columna(tabla: list):
    """
    Agrega un nuevo encabezado a la lista de columnas y solicita el dato correspondiente para cada fila existente en la matriz, manteniendo la sincronización dimensional.

    Parámetros:
        tabla (list): Tabla individual [nombre, columnas, matriz] (mutada por referencia).

    Retorna:
        None: Actualiza tabla[1] y cada fila de tabla[2] en memoria.
    """
    columnas = tabla[1]
    matriz = tabla[2]

    nombre_col = input("Ingrese el nombre de la columna nueva: ")

    while len(nombre_col) == 0:
        print("El nombre no puede estar vacio")

        nombre_col = input("Ingrese el nombre de la columna nueva: ")

    columnas += [nombre_col]

    for i in range(len(matriz)):
        dato = input(f"Ingrese el dato para la {nombre_col} para la fila {i + 1}: ")
        if es_un_numero(dato):
            matriz[i] += [int(dato)]
        else:
            matriz[i] += [dato]

    print("Columna agregada")




def modificar_tablas(tablas_creadas: list):
    """
    Submenú coordinador que permite elegir una tabla y derivar la 
    edición hacia modificación de celda, agregado de fila o agregado de columna.

    Parámetros:
        tablas_creadas (list): Lista de tablas del proyecto activo.

    Retorna:
        None: Delega la mutación por referencia a la función elegida.
    """
    if len(tablas_creadas) == 0:
        print("Error: no hay tablas creadas.")

    else:
        indice = seleccionar_tabla(tablas_creadas, "Seleccione una tabla para editar: ")
        tabla_seleccionada = tablas_creadas[indice]

        print(f"\n--- EDITANDO TABLA: {tabla_seleccionada[0]} ---")
        print("1. Modificar un dato (celda)")
        print("2. Agregar una fila")
        print("3. Agregar una columna")

        opcion_valida = False

        while opcion_valida == False:
            entrada = input("Seleccione que desea hacer: ")

            if es_un_numero(entrada) and validar_rango(int(entrada), 1, 3):
                opcion = int(entrada)
                opcion_valida = True
            else:
                print("Error, ingrese una opcion entre 1 y 3")

        if opcion == 1:
            modificar_celda(tabla_seleccionada)
        elif opcion == 2:
            agregar_fila(tabla_seleccionada)
        elif opcion == 3:
            agregar_columna(tabla_seleccionada)