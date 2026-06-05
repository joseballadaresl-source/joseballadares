import requests

print("=== PERSONAJES DE HARRY POTTER ===")

nombre_busqueda = input("Ingrese nombre del personaje: ").lower()

url = "https://hp-api.onrender.com/api/characters"

respuesta = requests.get(url)

if respuesta.status_code == 200:

    personajes = respuesta.json()

    encontrado = False

    for personaje in personajes:

        nombre = personaje["name"].lower()

        if nombre_busqueda in nombre:

            encontrado = True

            print("\n=== PERSONAJE ENCONTRADO ===")
            print(f"Nombre: {personaje['name']}")
            print(f"Casa: {personaje['house']}")
            print(f"Actor: {personaje['actor']}")
            print(f"Especie: {personaje['species']}")
            print(f"Género: {personaje['gender']}")
            print(f"Patronus: {personaje['patronus']}")
            print(f"Mago: {personaje['wizard']}")

    if not encontrado:
        print("No se encontró el personaje")

else:
    print("Error al conectar con la API")