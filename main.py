
from utils import inventario, reportes, validaciones


def main():
    # Pregunta 02.
    print("***********************************************")
    print("*** Sistema de Inventario 'Ferretería 24/7' ***")
    print("***********************************************")
    print("\n")

    # 1. Registrar cantidad de productos
    cantidad_productos = validaciones.solicitar_entero_positivo("Ingrese la cantidad total de productos a registrar: ")
    
    lista_de_productos = []
    codigos_registrados = set()
    
    # 2. Bucle para ingresar datos de cada producto
    for i in range(cantidad_productos):
        print(f"\n--- Ingresando datos del Producto N° {i + 1} ---")
        
        codigo = validaciones.solicitar_codigo_unico("Código de producto: ", codigos_registrados)
        nombre = validaciones.solicitar_nombre_valido("Nombre del producto: ")
        categoria = validaciones.solicitar_nombre_valido("Categoría (ej. Herramientas): ")
        precio = validaciones.solicitar_flotante_positivo("Precio unitario (S/): ")
        stock = validaciones.solicitar_entero_no_negativo("Cantidad en stock: ")
        
        # 3. y 4. Crear diccionario y añadir a la lista
        producto = {
            "codigo": codigo,
            "nombre": nombre,
            "categoria": categoria,
            "precio": precio,
            "stock": stock,
            "valor_inventario": precio * stock  # Se calcula y añade el valor individual
        }
        
        lista_de_productos.append(producto)
        codigos_registrados.add(codigo)

    # 5. Generar reportes y análisis si hay productos
    if lista_de_productos:
        reportes.mostrar_reporte_detallado(lista_de_productos)
        analisis = inventario.analizar_inventario(lista_de_productos)
        reportes.mostrar_estadisticas(analisis)
    else:
        print("\nNo se registraron productos. No hay reportes para generar.")
        
    print("\nPrograma finalizado. ¡Gracias por usar el sistema! - By Nielsen Puma")
    
if __name__ == "__main__":
    main()