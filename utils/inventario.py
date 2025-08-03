
def analizar_inventario(lista_productos: list) -> dict:
    
    # Función que procesa la lista de productos para calcular totales y encontrar máximos/mínimos.
    
    if not lista_productos:
        return {
            "valor_total_inventario": 0,
            "categoria_mayor_valor": None,
            "producto_mayor_valor": None,
            "producto_menor_valor": None
        }

    # Calcular el valor total del inventario
    valor_total = sum(p['valor_inventario'] for p in lista_productos)

    # Encontrar producto con mayor y menor valor
    producto_max = max(lista_productos, key=lambda p: p['valor_inventario'])
    producto_min = min(lista_productos, key=lambda p: p['valor_inventario'])

    # Calcular el valor total por categoría
    valores_categoria = {}
    for p in lista_productos:
        categoria = p['categoria']
        valor = p['valor_inventario']
        valores_categoria[categoria] = valores_categoria.get(categoria, 0) + valor
    
    # Encontrar la categoría con el mayor valor
    categoria_max = max(valores_categoria, key=valores_categoria.get) if valores_categoria else None

    return {
        "valor_total_inventario": valor_total,
        "categoria_mayor_valor": categoria_max,
        "producto_mayor_valor": producto_max,
        "producto_menor_valor": producto_min
    }