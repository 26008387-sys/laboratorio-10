import re


def validar_registro():
    # Lectura de datos del usuario
    nombre = input("Ingrese el nombre completo: ").strip()
    identificacion = input("Ingrese el número de identificación: ").strip()

    # Expresiones regulares con soporte para acentos en español
    patron_nombre = r"^[A-ZÁÉÍÓÚÑ][a-záéíóúñü]+( [A-ZÁÉÍÓÚÑ][a-záéíóúñü]+){1,2}$"
    patron_personal = r"^\d{9}$"
    patron_empresa = r"^EMP-\d{4}-\d{4}$"

    # Banderas de validación
    nombre_valido = bool(re.match(patron_nombre, nombre))
    es_personal = bool(re.match(patron_personal, identificacion))
    es_empresa = bool(re.match(patron_empresa, identificacion))

    # Despliegue de resultados de nombre
    if not nombre_valido:
        print("Error: El nombre completo es inválido.")

    # Despliegue de resultados de identificación
    if es_personal:
        print("Identificación válida: Personal.")
    elif es_empresa:
        print("Identificación válida: Empresa.")
    else:
        print("Error: El número de identificación es inválido.")


if __name__ == "__main__":
    validar_registro()
