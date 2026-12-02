# Crear el grafo de distritos de Lima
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


def consultar_distrito(distrito):

    if distrito in grafo:
        print("\nDistrito:", distrito)
        print("Distritos vecinos:")

        for vecino in grafo[distrito]:
            print("-", vecino)

    else:
        print("\nEl distrito", distrito, "no existe en el mapa.")



print("===== RED DE CONEXIONES DE LIMA =====")

for distrito, vecinos in grafo.items():
    print(distrito, ":", vecinos)



nombre = input("\nIngrese el distrito que desea consultar: ")

consultar_distrito(nombre)