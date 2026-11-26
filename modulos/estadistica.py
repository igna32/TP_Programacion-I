from modulos.tablas import seleccionar_tabla
from modulos.funciones import es_un_numero, validar_rango

def mostrar_frecuencias(datos: list):
    """
    Calcula y muestra el conteo total de registros y la frecuencia absoluta de aparición de cada valor único (aplicable tanto a texto como a números).

    Parámetros:
        datos (list): Lista con todos los valores extraídos de la columna seleccionada.

    Retorna:
        None: Imprime el desglose de frecuencias por consola.
    """
    print(f"Conteo total de datos: {len(datos)}")

    valores_unicos = []
    conteo_frecuencias = []

    for i in range(len(datos)):
        val = datos[i]
        encontrado = False

        for j in range(len(valores_unicos)):
            if valores_unicos[j] == val:
                conteo_frecuencias[j] += 1
                encontrado = True

        if encontrado == False:
            valores_unicos += [val]
            conteo_frecuencias += [1]

    print("Frecuencias individuales: ")
    for i in range(len(valores_unicos)):
        print(f"El valor {valores_unicos[i]}: aparece {conteo_frecuencias[i]} vez/veces")


def calcular_medidas_numericas(valores: list):
    """
    Calcula e imprime medidas de rango (mínimo, máximo, amplitud), tendencia central (media aritmética y geométrica), dispersión (varianza y desviación estándar) y posición (mediana mediante ordenamiento burbuja).

    Parámetros:
        valores (list): Lista de enteros extraídos de la columna analizada.

    Retorna:
        None: Imprime el reporte matemático por consola sin alterar el orden de la lista original.
    """
    n = len(valores)
    val_max = valores[0]
    val_min = valores[0]

    for j in range(1, n):
        if valores[j] > val_max:
            val_max = valores[j]
        if valores[j] < val_min:
            val_min = valores[j]

    rango = val_max - val_min

    print("\n• Máximos y Mínimos:")
    print(f"  - Mínimo: {val_min}")
    print(f"  - Máximo: {val_max}")
    print(f"  - Rango: {rango}")

    suma_total = 0
    producto = 1

    for j in range(n):
        suma_total += valores[j]
        producto *= valores[j]

    prom_aritmetico = suma_total / n
    prom_geometrico = producto ** (1 / n)

    print("\n• Medidas de Tendencia Central:")
    print(f"  - Promedio Aritmético: {prom_aritmetico}")
    print(f"  - Promedio Geométrico: {prom_geometrico}")

    suma_cuadrados = 0
    for j in range(n):
        diferencia = valores[j] - prom_aritmetico
        suma_cuadrados += diferencia * diferencia

    varianza = suma_cuadrados / n
    desviacion_estandar = varianza ** 0.5

    print("\n• Medidas de Dispersión:")
    print(f"  - Varianza: {varianza}")
    print(f"  - Desviación Estándar: {desviacion_estandar}")

    valores_ordenados = []
    for j in range(n):
        valores_ordenados += [valores[j]]

    for j in range(n - 1):
        for k in range(n - 1 - j):
            if valores_ordenados[k] > valores_ordenados[k + 1]:
                aux = valores_ordenados[k]
                valores_ordenados[k] = valores_ordenados[k + 1]
                valores_ordenados[k + 1] = aux

    mitad = n // 2
    if n % 2 != 0:
        mediana = valores_ordenados[mitad]
    else:
        mediana = (valores_ordenados[mitad - 1] + valores_ordenados[mitad]) / 2

    print("\n• Medidas de Posición:")
    print(f"  - Mediana: {mediana}")


def calcular_estadisticas(tablas_creadas: list):
    """
    Orquesta el análisis estadístico permitiendo elegir tabla y columna, separando los datos en lista general (para frecuencias) y lista numérica (para medidas matemáticas).

    Parámetros:
        tablas_creadas (list): Lista de tablas del proyecto activo.

    Retorna:
        None: Genera el reporte estadístico completo en consola.
    """
    if len(tablas_creadas) == 0:
        print("Error: no hay tablas creadas para analizar.")

    else:

        indice_tabla = seleccionar_tabla(tablas_creadas, "SELECCIONE UNA TABLA PARA ESTADÍSTICAS")

        tabla_seleccionada = tablas_creadas[indice_tabla]
        nombre = tabla_seleccionada[0]
        columnas = tabla_seleccionada[1]
        matriz = tabla_seleccionada[2]

        if len(matriz) == 0:
            print("La tabla seleccionada no tiene filas para analizar.")

        else:
            print(f"\nAnalizando la tabla: {nombre}")
            print("\nColumnas disponibles:")
            for k in range(len(columnas)):
                print(f"{k + 1}. {columnas[k]}")

            columna_valida = False
            while columna_valida == False:
                entrada_columna = input(f"Seleccione la columna a analizar (1 a {len(columnas)}): ")

                if es_un_numero(entrada_columna) and validar_rango(int(entrada_columna), 1, len(columnas)):
                    k_col = int(entrada_columna) - 1
                    columna_valida = True
                else:
                    print("Error: ingrese un número de columna válido.")

            todos_los_datos = []
            valores_numericos = []

            for j in range(len(matriz)):
                dato = matriz[j][k_col]
                todos_los_datos += [dato]

                dato_str = str(dato)
                if es_un_numero(dato_str):
                    valores_numericos += [int(dato_str)]

            print("\n=============================================")
            print(f"      REPORTE ESTADÍSTICO: {columnas[k_col]}")
            print("=============================================")

            mostrar_frecuencias(todos_los_datos)

            if len(valores_numericos) > 0:
                calcular_medidas_numericas(valores_numericos)
            else:
                print("\n• Medidas Numéricas:")
                print("  - La columna contiene datos de texto, no se calculan promedios ni dispersión.")

            print("=============================================")