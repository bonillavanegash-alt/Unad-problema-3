# Problema 3: Auditoría de inventario
# Curso: Fundamentos de Programación - Código 213022
# Fase 5 - Evaluación Final POA

def calcular_pedido(stock_actual, stock_minimo):
    """
    Calcula la cantidad a pedir para un artículo.
    Retorna la diferencia si stock_actual < stock_minimo, de lo contrario 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

def main():
    # Matriz con al menos 5 artículos: [Código, Nombre, Stock Actual, Stock Mínimo]
    inventario = [
        ["A001", "Laptop", 15, 20],
        ["B002", "Mouse", 5, 10],
        ["C003", "Teclado", 25, 20],
        ["D004", "Monitor", 2, 5],
        ["E005", "Audífonos", 8, 8],
        ["F006", "Webcam", 0, 3]   # Artículo extra para demostrar
    ]
    
    print("=== LISTA DE PEDIDOS GENERADA ===")
    print("-" * 40)
    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad = calcular_pedido(stock_actual, stock_minimo)
        if cantidad > 0:
            print(f"Artículo: {nombre} (Código: {codigo}) -> Cantidad a pedir: {cantidad}")
        else:
            print(f"Artículo: {nombre} (Código: {codigo}) -> No necesita pedido")
    print("-" * 40)

if __name__ == "__main__":
    main()