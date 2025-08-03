
def mostrar_reporte_detallado(lista_productos: list):
    # Función que muestra la tabla detallada de todos los productos en el inventario.
    print("\n" + "="*115)
    print("REPORTE DETALLADO DEL INVENTARIO".center(115))
    print("="*115)
    
    # Encabezados
    header = f"{'CÓDIGO':<15} | {'NOMBRE':<30} | {'CATEGORÍA':<20} | {'PRECIO UNIT.':>15} | {'STOCK':>5} | {'VALOR':<12}"
    print(header)
    print("-"*115)

    # Tabla de productos
    for p in lista_productos:
        precio_str = f"S/ {p['precio']:.2f}"
        valor_str = f"S/ {p['valor_inventario']:.2f}"
        print(f"{p['codigo']:<15} | {p['nombre']:<30} | {p['categoria']:^20} | {precio_str:>15} | {p['stock']:^5} | {valor_str:>12}")
    
    print("="*115)

def mostrar_estadisticas(analisis: dict):
    # Función que muestra las estadísticas generales calculadas del inventario.
    print("\n" + "="*60)
    print("RESUMEN Y ESTADÍSTICAS DEL INVENTARIO".center(60))
    print("="*60)

    total_str = f"S/ {analisis['valor_total_inventario']:.2f}"
    print(f"Valor Total del Inventario General: {total_str}")
    
    if analisis['categoria_mayor_valor']:
        print(f"Categoría con Mayor Valor: {analisis['categoria_mayor_valor']}")
    
    if analisis['producto_mayor_valor']:
        prod_max = analisis['producto_mayor_valor']
        max_val_str = f"S/ {prod_max['valor_inventario']:.2f}"
        print(f"Producto con Mayor Valor: {prod_max['nombre']} ({max_val_str})")

    if analisis['producto_menor_valor']:
        prod_min = analisis['producto_menor_valor']
        min_val_str = f"S/ {prod_min['valor_inventario']:.2f}"
        print(f"Producto con Menor Valor: {prod_min['nombre']} ({min_val_str})")
    
    print("="*60)