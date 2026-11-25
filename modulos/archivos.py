def guardar_usuarios(usuarios_registrados: list, ruta: str = "usuarios.csv"):
    archivo = open(ruta, "w", encoding="utf-8")
    for i in range(len(usuarios_registrados)):
        linea = f"{usuarios_registrados[i][0]};{usuarios_registrados[i][1]}\n"
        archivo.write(linea)
    archivo.close()


def cargar_usuarios(usuarios_registrados:list, ruta:str="usuarios.csv"):
    archivo = open(ruta, "w", encoding="utf-8")
    
    for i in range(len(usuarios_registrados)):
        linea = f"{usuarios_registrados[i][0]};{usuarios_registrados[i][1]}\n"
        archivo.write(linea)
        archivo.close()
        for i in range(len(linea)):
            linea_limpia= linea[i].strip()
            if linea_limpia > 0:
                partes = linea_limpia.strip(";")
                usuarios += [[partes[0], partes[1]]]

            return usuarios

def guardar_proyectos(proyectos:dict, ruta: str):
    archivo = open(ruta, "w", encoding="utf-8")

    for nombre_proyecto in proyectos:
        archivo.write(f"PROYECTO;{nombre_proyecto}\n")
        lista_tablas = proyectos[nombre_proyecto]

        