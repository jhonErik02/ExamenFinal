inventario = [
    {"id": 304, "nombre": "Teclado mecánico", "stock": 12},
    {"id": 118, "nombre": "Mouse inalámbrico", "stock": 25},
    {"id": 512, "nombre": "Monitor 24 pulgadas", "stock": 7},
    {"id": 209, "nombre": "Cable HDMI", "stock": 40},
    {"id": 450, "nombre": "Webcam HD", "stock": 15}
]


def buscarProducto(lista, idBuscado):

    iteraciones = 0


    for i in range(len(lista)):

        iteraciones += 1

        if lista[i]["id"] == idBuscado:

            print("\nPRODUCTO ENCONTRADO")
            print("ID:", lista[i]["id"])
            print("Nombre:", lista[i]["nombre"])
            print("Stock:", lista[i]["stock"])
            print("Indice:", i)
            print("Total de iteraciones:", iteraciones)

            return

    print("\nProducto no encontrado")
    print("Total de iteraciones:", iteraciones)


print("===== BUSQUEDA DE PRODUCTOS =====")

idBuscado = int(input("Ingrese el ID del producto: "))

buscarProducto(inventario, idBuscado)