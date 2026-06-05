import requests

def mostrar_menu():
    print("\n=== CONSULTA API RICK AND MORTY ===")
    print("1. Buscar personaje")
    print("2. Ver personajes")
    print("3. Salir")

while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Ingrese nombre del personaje: ")
        url = f"https://rickandmortyapi.com/api/character/?name={nombre}"

        respuesta = requests.get(url)

        if respuesta.status_code == 200:
            datos = respuesta.json()

            for personaje in datos["results"]:
                print("\n--- PERSONAJE ENCONTRADO ---")
                print("Nombre:", personaje["name"])
                print("Estado:", personaje["status"])
                print("Especie:", personaje["species"])
                print("Género:", personaje["gender"])
        else:
            print("No se encontró el personaje")

    elif opcion == "2":
        url = "https://rickandmortyapi.com/api/character"
        respuesta = requests.get(url)

        if respuesta.status_code == 200:
            datos = respuesta.json()

            print("\nLISTA DE PERSONAJES:")
            for personaje in datos["results"][:10]:
                print("-", personaje["name"])

    elif opcion == "3":
        print("Programa finalizado")
        break

    else:
        print("Opción inválida")