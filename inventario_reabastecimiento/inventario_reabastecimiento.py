
# Programa para gestionar el inventario y calcular el reabastecimiento

# Matriz con los datos de los articulos:
# [Codigo, Nombre, Stock actual, Stock minimo]

inventario = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 15, 8],
    ["A003", "Monitor", 3, 7],
    ["A004", "Impresora", 4, 12],
    ["A005", "Audifonos", 20, 10]
]


# Funcion para calcular la cantidad que se debe solicitar
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Funcion para mostrar el reporte del inventario
def mostrar_reporte(inventario):

    print("===== REPORTE DE REABASTECIMIENTO =====")
    print("Articulo\tStock actual\tStock minimo\tCantidad a pedir")

    for articulo in inventario:

        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_reabastecimiento(
            stock_actual, stock_minimo
        )

        print(
            nombre, "\t\t",
            stock_actual, "\t\t",
            stock_minimo, "\t\t",
            cantidad
        )


# Ejecutar el programa
mostrar_reporte(inventario)
