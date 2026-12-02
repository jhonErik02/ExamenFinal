grafo = {
    "La Molina": ["Ate", "San Borja", "Surco"],
    "Ate": ["La Molina", "Santa Anita", "San Luis"],
    "Santa Anita": ["Ate", "San Luis", "El Agustino"],
    "San Luis": ["Ate", "Santa Anita", "San Borja", "La Victoria"],
    "San Borja": ["La Molina", "San Luis", "Surco", "Surquillo"],
    "Surco": ["La Molina", "San Borja", "Barranco", "Chorrillos"],
    "Surquillo": ["San Borja", "Miraflores", "Barranco"],
    "Miraflores": ["Surquillo", "San Isidro", "Barranco"],
    "Barranco": ["Surco", "Surquillo", "Miraflores", "Chorrillos"],
    "Chorrillos": ["Surco", "Barranco"]
}


def buscarRuta(grafo, origen, destino):

    if origen not in grafo or destino not in grafo:
        print("El distrito no existe en el mapa.")
        return

    cola = deque([[origen]])
    visitados = {origen}

    while cola:

        ruta = cola.popleft()
        distrito = ruta[-1]

    
        if distrito == destino:
            print("\nRuta mas corta encontrada:")
            print(" -> ".join(ruta))
            print("Cantidad de tramos:", len(ruta) - 1)
            return ruta

       
        for vecino in grafo[distrito]:

            if vecino not in visitados:
                visitados.add(vecino)
                nueva_ruta = ruta + [vecino]
                cola.append(nueva_ruta)

    print("No existe una ruta entre los distritos.")



print("===== BUSQUEDA DE RUTA MÁS CORTA=====")

origen = input("Ingrese distrito de origen: ")
destino = input("Ingrese distrito de destino: ")

buscarRuta(grafo, origen, destino)