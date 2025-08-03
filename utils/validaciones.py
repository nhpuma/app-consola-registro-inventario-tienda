def solicitar_entero_positivo(mensaje: str) -> int:
    # Función Solicita un número entero positivo y lo valida
    while True:
        try:
            valor = int(input(mensaje))
            if valor > 0:
                return valor
            else:
                print("Error: El número debe ser positivo...")
        except ValueError:
            print("Error: Por favor, ingrese un número entero válido.")
            
def solicitar_entero_no_negativo(mensaje: str) -> int:
    # Función que solicita un número entero y valida que sea mayor o igual a cero.
    while True:
        try:
            valor = int(input(mensaje))
            if valor >= 0:
                return valor
            else:
                print("Error: El número no puede ser negativo")
        except ValueError:
            print("Error: Por favor, ingrese un número entero válido.")
            
def solicitar_flotante_positivo(mensaje: str) -> float:
    # Función que solicita un número flotante (decimal) y valida que sea mayor a cero.
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0:
                return valor
            else:
                print("Error: El precio debe ser un valor positivo.")
        except ValueError:
            print("Error: Por favor, ingrese un número válido.")
            
def solicitar_cadena_no_vacia(mensaje: str) -> str:
    # Función que Solicita una cadena de texto y valida que no esté vacía
    while True:
        cadena = input(mensaje).strip()
        if cadena:
            return cadena
        else:
            print("Error: Este campo no puede estar vacío.")

def solicitar_codigo_unico(mensaje: str, codigos_existentes: set) -> str:
    # Función que solicita un código y valida que sea único y alfanumérico
    while True:
        codigo = solicitar_cadena_no_vacia(mensaje)
        
        # Verificación de que el código sea alfanumérico
        tiene_letra = any( c.isalpha() for c in codigo)
        tiene_numero = any(c.isdigit() for c in codigo)
        if not codigo.isalnum():
            print("Error: El código debe contener solo letras y números (sin espacios ni símbolos).")
        elif not tiene_letra or not tiene_numero:
            print("Error: El código debe contener al menos una letra y al menos un número")
        elif codigo in codigos_existentes:
            print("Error: El código ya existe. Por favor, ingrese uno diferente.")
        else:
            return codigo.upper()
            
            
def solicitar_nombre_valido(mensaje: str) -> str:
    # Función que solicita un nombre y valida que no esté vacío y que no contenga solo números
    while True:
        nombre = solicitar_cadena_no_vacia(mensaje)
        if nombre.replace(" ", "").isdigit():
            print("Error: El nombre no puede consistir únicamente en números.")
        else:
            return nombre