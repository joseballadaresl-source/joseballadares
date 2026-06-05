
import requests
import os
import time

BASE_URL = "https://dragonball-api.com/api"

def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear")


def pausar():
    input("\nPresione ENTER para continuar...")


def obtener_personajes():
    """
    Obtiene personajes desde la API
    """

    try:
        respuesta = requests.get(f"{BASE_URL}/characters")

        if respuesta.status_code == 200:

            datos = respuesta.json()

            personajes = datos["items"]

            print("\n========== PERSONAJES ==========\n")

            for personaje in personajes[:10]:

                print(f"ID: {personaje['id']}")
                print(f"Nombre: {personaje['name']}")
                print(f"Raza: {personaje['race']}")
                print(f"Género: {personaje['gender']}")
                print(f"Ki: {personaje['ki']}")
                print("-" * 40)

        else:
            print("Error al obtener personajes")

    except Exception as e:
        print("Ocurrió un error:", e)

    pausar()


def buscar_personaje():
    """
    Busca un personaje por nombre
    """

    nombre = input("\nIngrese el nombre del personaje: ")

    try:
        respuesta = requests.get(f"{BASE_URL}/characters")

        if respuesta.status_code == 200:

            datos = respuesta.json()

            personajes = datos["items"]

            encontrado = False

            for personaje in personajes:

                if personaje["name"].lower() == nombre.lower():

                    encontrado = True

                    print("\n========== PERSONAJE ENCONTRADO ==========\n")

                    print(f"ID: {personaje['id']}")
                    print(f"Nombre: {personaje['name']}")
                    print(f"Raza: {personaje['race']}")
                    print(f"Género: {personaje['gender']}")
                    print(f"Ki Base: {personaje['ki']}")
                    print(f"Ki Máximo: {personaje['maxKi']}")
                    print(f"Afiliación: {personaje['affiliation']}")
                    print(f"Descripción:\n{personaje['description']}\n")

                    print(f"Imagen: {personaje['image']}")

            if not encontrado:
                print("\nNo se encontró el personaje.")

        else:
            print("Error al conectarse con la API")

    except Exception as e:
        print("Ocurrió un error:", e)

    pausar()


def ver_detalle_por_id():
    """
    Muestra el detalle completo de un personaje usando ID
    """

    id_personaje = input("\nIngrese el ID del personaje: ")

    try:

        respuesta = requests.get(f"{BASE_URL}/characters/{id_personaje}")

        if respuesta.status_code == 200:

            personaje = respuesta.json()

            print("\n========== DETALLE DEL PERSONAJE ==========\n")

            print(f"ID: {personaje['id']}")
            print(f"Nombre: {personaje['name']}")
            print(f"Raza: {personaje['race']}")
            print(f"Género: {personaje['gender']}")
            print(f"Ki Base: {personaje['ki']}")
            print(f"Ki Máximo: {personaje['maxKi']}")
            print(f"Afiliación: {personaje['affiliation']}")
            print(f"Planeta de Origen: {personaje['originPlanet']['name']}")

            print("\nDescripción:")
            print(personaje['description'])

            print("\nTransformaciones:")

            transformaciones = personaje["transformations"]

            if len(transformaciones) == 0:
                print("No tiene transformaciones registradas.")

            else:

                for t in transformaciones:

                    print(f"\n- Nombre: {t['name']}")
                    print(f"  Ki: {t['ki']}")

            print(f"\nImagen:")
            print(personaje['image'])

        else:
            print("Personaje no encontrado")

    except Exception as e:
        print("Ocurrió un error:", e)

    pausar()


def mostrar_planetas():
    """
    Muestra planetas disponibles
    """

    try:

        respuesta = requests.get(f"{BASE_URL}/planets")

        if respuesta.status_code == 200:

            datos = respuesta.json()

            planetas = datos["items"]

            print("\n========== PLANETAS ==========\n")

            for planeta in planetas:

                print(f"ID: {planeta['id']}")
                print(f"Nombre: {planeta['name']}")
                print(f"Descripción: {planeta['description'][:100]}...")
                print("-" * 50)

        else:
            print("Error al obtener planetas")

    except Exception as e:
        print("Ocurrió un error:", e)

    pausar()


def menu():
    """
    Menú principal
    """

    while True:

        limpiar_pantalla()

        print("=" * 50)
        print("      DRAGON BALL API - PYTHON")
        print("=" * 50)

        print("\n1. Ver personajes")
        print("2. Buscar personaje por nombre")
        print("3. Ver detalle por ID")
        print("4. Ver planetas")
        print("5. Salir")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            obtener_personajes()

        elif opcion == "2":
            buscar_personaje()

        elif opcion == "3":
            ver_detalle_por_id()

        elif opcion == "4":
            mostrar_planetas()

        elif opcion == "5":

            print("\nCerrando programa...")
            time.sleep(1)

            limpiar_pantalla()

            print("Programa finalizado.")
            break

        else:
            print("\nOpción inválida")
            pausar()

menu()