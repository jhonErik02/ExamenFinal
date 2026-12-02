ordenesServicio = [
    {"codigo": 2010, "servicio": "Mantenimiento preventivo", "costo": 120},
    {"codigo": 2024, "servicio": "Cambio de bateria", "costo": 180},
    {"codigo": 2039, "servicio": "Diagnostico general", "costo": 90},
    {"codigo": 2055, "servicio": "Alineacion y balanceo", "costo": 150},
    {"codigo": 2071, "servicio": "Revision de frenos", "costo": 210},
    {"codigo": 2088, "servicio": "Limpieza de inyectores", "costo": 240},
    {"codigo": 2104, "servicio": "Cambio de aceite", "costo": 160}
]


def buscarOrdenBinaria(lista, codigoBuscado):

    inicio = 0
    fin = len(lista) - 1
    saltos = 0

    while inicio <= fin:

        medio = (inicio + fin) // 2
        saltos += 1

        if lista[medio]["codigo"] == codigoBuscado:

            print("\nORDEN ENCONTRADA")
            print("Codigo:", lista[medio]["codigo"])
            print("Servicio:", lista[medio]["servicio"])
            print("Costo: S/", lista[medio]["costo"])
            print("Indice:", medio)
            print("Total de saltos:", saltos)

            return

        elif codigoBuscado < lista[medio]["codigo"]:

            fin = medio - 1

        else:

            inicio = medio + 1

    print("\nOrden no encontrada.")
    print("Total de saltos:", saltos)



print("===== BUSQUEDA BINARIA DE ORDENES =====")

codigo = int(input("Ingrese el codigo de la orden: "))

buscarOrdenBinaria(ordenesServicio, codigo)



