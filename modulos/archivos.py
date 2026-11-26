from modulos.funciones import es_un_numero

def guardar_usuarios(usuarios_registrados: list, ruta: str = "modulos/data/usuarios.csv"):
    """
    Sobrescribe el archivo CSV de usuarios volcando cada par [usuario, contraseña] separado por punto y coma.

    Parámetros:
        usuarios_registrados (list): Lista actualizada de credenciales [usuario, contraseña].
        ruta (str, opcional): Ruta destino del archivo CSV (por defecto 'modulos/data/usuarios.csv').

    Retorna:
        None: Escribe los registros en disco y cierra el archivo.
    """
    archivo = open(ruta, "w", encoding="utf-8")
    for i in range(len(usuarios_registrados)):
        linea = f"{usuarios_registrados[i][0]};{usuarios_registrados[i][1]}\n"
        archivo.write(linea)
    archivo.close()


def cargar_usuarios(usuarios_registrados: list, ruta: str = "modulos/data/usuarios.csv") -> list:
    """
    Lee línea por línea el archivo CSV de usuarios, separa usuario y contraseña por ';' y agrega a la lista en memoria aquellos usuarios que no estén duplicados.

    Parámetros:
        usuarios_registrados (list): Lista base de usuarios iniciales (mutada por referencia).
        ruta (str, opcional): Ruta origen del archivo CSV.

    Retorna:
        list: Lista consolidada con los usuarios iniciales y los recuperados del archivo.
    """
    archivo = open(ruta, "r", encoding="utf-8")
    lineas = archivo.readlines()
    archivo.close()

    for i in range(len(lineas)):
        linea = lineas[i].strip()
        if len(linea) > 0:
            partes = linea.split(";")
            if len(partes) >= 2:
                usuario_existente = False
                for j in range(len(usuarios_registrados)):
                    if usuarios_registrados[j][0] == partes[0]:
                        usuario_existente = True

                if not usuario_existente:
                    usuarios_registrados += [[partes[0], partes[1]]]

    return usuarios_registrados

def guardar_proyectos(proyectos: dict, ruta: str = "modulos/data/proyectos.csv"):
    """
    Serializa la estructura completa del diccionario de proyectos en un archivo CSV
    utilizando etiquetas de tipo de línea (PROYECTO, TABLA y FILA) y separadores ';' y ','.

    Parámetros:
        proyectos (dict): Diccionario maestro donde cada clave es el nombre de un proyecto y su valor es la lista de tablas asociadas.
        ruta (str, opcional): Ruta destino del archivo CSV (por defecto 'modulos/data/proyectos.csv').

    Retorna:
        None: Sobrescribe el archivo con el estado actual de los proyectos y lo cierra.
    """
    archivo = open(ruta, "w", encoding="utf-8")

    for nombre_proy in proyectos:
        archivo.write(f"PROYECTO;{nombre_proy}\n")
        lista_tablas = proyectos[nombre_proy]

        for t in range(len(lista_tablas)):
            nombre_tabla = lista_tablas[t][0]
            columnas = lista_tablas[t][1]
            matriz = lista_tablas[t][2]

            cols_str = ""
            for c in range(len(columnas)):
                cols_str += str(columnas[c])
                if c < len(columnas) - 1:
                    cols_str += ","

            archivo.write(f"TABLA;{nombre_proy};{nombre_tabla};{cols_str}\n")

            for f in range(len(matriz)):
                fila_str = ""
                for c in range(len(matriz[f])):
                    fila_str += str(matriz[f][c])
                    if c < len(matriz[f]) - 1:
                        fila_str += ","
                archivo.write(f"FILA;{nombre_proy};{nombre_tabla};{fila_str}\n")

    archivo.close()


def cargar_proyectos(ruta: str = "modulos/data/proyectos.csv") -> dict:
    """
    Lee el archivo CSV de proyectos interpretando las etiquetas PROYECTO, TABLA y FILA, 
    reconstruye las listas de columnas y matrices con tipado numérico y devuelve el diccionario completo.

    Parámetros:
        ruta (str, opcional): Ruta origen del archivo CSV.

    Retorna:
        dict: Diccionario completo de proyectos listo para operar en el menú principal.
    """
    proyectos = {}
    archivo = open(ruta, "r", encoding="utf-8")
    lineas = archivo.readlines()
    archivo.close()

    for i in range(len(lineas)):
        linea_limpia = lineas[i].strip()

        if len(linea_limpia) > 0:
            partes = linea_limpia.split(";")
            tipo = partes[0]

            if tipo == "PROYECTO":
                nombre_proy = partes[1]
                proyectos[nombre_proy] = []

            elif tipo == "TABLA":
                nombre_proy = partes[1]
                nombre_tabla = partes[2]
                columnas = partes[3].split(",")
                nueva_tabla = [nombre_tabla, columnas, []]
                proyectos[nombre_proy] += [nueva_tabla]

            elif tipo == "FILA":
                nombre_proy = partes[1]
                nombre_tabla = partes[2]
                datos_crudos = partes[3].split(",")

                fila_convertida = []
                for j in range(len(datos_crudos)):
                    if es_un_numero(datos_crudos[j]):
                        fila_convertida += [int(datos_crudos[j])]
                    else:
                        fila_convertida += [datos_crudos[j]]

                lista_tablas = proyectos[nombre_proy]
                for t in range(len(lista_tablas)):
                    if lista_tablas[t][0] == nombre_tabla:
                        lista_tablas[t][2] += [fila_convertida]

    return proyectos

