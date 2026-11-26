
def validar_rango(numero: int, minimo: int, maximo: int) -> bool:
    """
    Verifica de forma recursiva si un número entero se encuentra dentro de un intervalo cerrado [minimo, maximo].

    Parámetros:
        numero (int): Valor entero a evaluar.
        minimo (int): Límite inferior permitido (inclusive).
        maximo (int): Límite superior permitido (inclusive).

    Retorna:
        bool: True si numero está entre minimo y maximo; False en caso contrario.
    """
    if minimo > maximo:
        respuesta = False

    elif numero == minimo:
        respuesta = True

    else:
        respuesta = validar_rango(numero, minimo + 1, maximo)

    return respuesta


def es_par(numero: int) -> bool:
    """
    Determina de forma recursiva si un número entero (positivo, negativo o cero) es par.

    Parámetros:
        numero (int): Número entero a evaluar.

    Retorna:
        bool: True si el número es divisible por 2; False si es impar.
    """
    if numero < 0:
        respuesta = es_par(-numero)

    elif numero == 0:
        respuesta = True

    elif numero == 1:
        respuesta = False

    else:
        respuesta = es_par(numero - 2)

    return respuesta


def es_primo(numero: int, divisor: int = 0) -> bool:
    """
    Evalúa de forma recursiva si un número entero es primo probando divisores decrecientes.

    Parámetros:
        numero (int): Número entero a evaluar.
        divisor (int, opcional): Divisor actual de prueba. Por defecto 0 (inicia en numero - 1).

    Retorna:
        bool: True si el número es mayor a 1 y solo divisible por 1 y por sí mismo; False en caso contrario.
    """
    if numero < 0:
        numero = -numero

    if numero <= 1:
        respuesta = False

    else:

        if divisor == 0:
            divisor = numero - 1

        if divisor == 1:
            respuesta = True

        elif numero % divisor == 0:
            respuesta = False

        else:
            respuesta = es_primo(numero, divisor - 1)

    return respuesta


def es_multiplo(numero_1: int, numero_2: int) -> bool:
    """
    Determina mediante restas sucesivas recursivas si numero_1 es múltiplo exacto de numero_2.

    Parámetros:
        numero_1 (int): Dividendo entero a evaluar.
        numero_2 (int): Divisor entero de referencia (distinto de cero).

    Retorna:
        bool: True si numero_1 es múltiplo de numero_2; False en caso contrario o si numero_2 es 0.
    """
    if numero_1 < 0:
        respuesta = es_multiplo(-numero_1, numero_2)

    elif numero_2 < 0:
        respuesta = es_multiplo(numero_1, -numero_2)

    elif numero_2 == 0:
        respuesta = False

    elif numero_1 == 0:
        respuesta = True

    elif numero_1 < numero_2:
        respuesta = False

    else:
        respuesta = es_multiplo(numero_1 - numero_2, numero_2)

    return respuesta


def es_un_numero(cadena: str) -> bool:
    """
    Valida manualmente carácter por carácter si una cadena representa un número entero válido (positivo o negativo).

    Parámetros:
        cadena (str): Texto ingresado por consola o leído desde archivo.

    Retorna:
        bool: True si todos los caracteres corresponden a dígitos numéricos (admitiendo '-' inicial); False si está vacía o contiene otros símbolos.
    """"""
    Valida manualmente carácter por carácter si una cadena representa un número entero válido (positivo o negativo).

    Parámetros:
        cadena (str): Texto ingresado por consola o leído desde archivo.

    Retorna:
        bool: True si todos los caracteres corresponden a dígitos numéricos (admitiendo '-' inicial); False si está vacía o contiene otros símbolos.
    """
    respuesta = True

    if len(cadena) == 0:
        respuesta = False

    else:

        inicio = 0

        if cadena[0] == '-':

            if len(cadena) == 1:
                respuesta = False

            inicio = 1

        for i in range(inicio, len(cadena)):

            if cadena[i] < '0' or cadena[i] > '9':
                respuesta = False

    return respuesta



