class Avion:
    def __init__(self, modelo, capacidad, combustible):
        self.modelo = modelo
        self.capacidad = capacidad
        self.combustible = combustible

    def cargar_combustible(self, litros):
        # este if sirve para que no se agreguen litros negativos o mas simple bajo de 0
        if litros > 0:
            self.combustible += litros
        else:
            # esto evita cantidades invalidas de combustible 
            print("Cantidad inválida")

    def volar(self, consumo):
        # este if revisa que tenga suficiente combustible como para emprender su vuelo 
        if self.combustible >= consumo:
            self.combustible -= consumo
        else:
            # esto evita que el avion vuele sin combustible 
            print("No hay suficiente combustible")

    def cambiar_capacidad(self, nueva_capacidad):
        # este if hace que la nueva capacidad sea en numeros positivos y no negativos 
        if nueva_capacidad > 0:
            self.capacidad = nueva_capacidad
        else:
            print("Capacidad inválida")


class Pasajero:
    def __init__(self, nombre, edad, asiento):
        self.nombre = nombre
        self.edad = edad
        self.asiento = asiento

    def cambiar_asiento(self, nuevo_asiento):
        # este if verifica que el asiento no este vacio para que no asignen asientos invalidos 
        if nuevo_asiento != "":
            self.asiento = nuevo_asiento
        else:
            # esto evita asignar asientos invalidos 
            print("Asiento inválido")

    def verificar_mayoria_edad(self):
        # este if comprueba que el pasajero no sea mayor de edad 
        if self.edad >= 18:
            return True
        else:
            # esto diferencia a los pasajeros menores con lo mayores de edad
            return False

    def cambiar_edad(self, nueva_edad):
        # este if valida que la edad sea un numero positivo
        if nueva_edad > 0:
            self.edad = nueva_edad
        else:
            print("Edad inválida")


class Vuelo:
    def __init__(self, codigo, destino, estado):
        self.codigo = codigo
        self.destino = destino
        self.estado = estado 

    def cambiar_estado(self, nuevo_estado):
        # este if verififca que el estado no este vacio
        if nuevo_estado != "":
            self.estado = nuevo_estado
        else:
            # esto evita estados invalidos 
            print("Estado inválido")

    def retrasar_vuelo(self, minutos):
        # este if verifica que el retraso sea en numeros positivos para que no haya retraso de vuelo 
        if minutos > 0:
            self.estado = "Retrasado"
        else:
            # esto no tiene logica retrasar un vuelo con los numeros negativos o 0 
            print("Minutos inválidos")

    def cambiar_destino(self, nuevo_destino):
        # este if valida que el destino sea valido
        if nuevo_destino != "":
            self.destino = nuevo_destino
        else:
            print("Destino inválido")


class Tripulacion:
    def __init__(self, nombre, rol, horas_trabajo):
        self.nombre = nombre
        self.rol = rol 
        self.horas_trabajo = horas_trabajo

    def asignar_horas(self, horas):
        # este if esta validando que las horas sean positivas 
        if horas > 0:
            self.horas_trabajo += horas
        else:
            # el sentido es que no se asignen horas invalidas o negativas
            print("Horas inválidas")

    def cambiar_rol(self, nuevo_rol):
        # este if esta validando que el rol sea valido
        if nuevo_rol != "":
            self.rol = nuevo_rol
        else:
            print("Rol inválido")

    def verificar_exceso_horas(self):
        # este if revisa si supera las 40 horas de trabajo para controlar la sobrecarga laboral  
        if self.horas_trabajo > 40:
            return True
        else:
            # esto ayuda a identificar si el tripulante esta dentro de un rango de horas laborales aceptable
            return False


# Ejemplo de uso
avion1 = Avion("Boeing 727 200 Tula Xa-mef 1:200 Jc Wings", 180, 5000)
avion1.volar(2500)
avion1.cargar_combustible(1500)

pasajero1 = Pasajero("kevin carrera", 25, "12A")
pasajero1.cambiar_asiento("14B")

vuelo1 = Vuelo("LA123", "iquique", "Programado")
vuelo1.retrasar_vuelo(30)

tripulante1 = Tripulacion("jeremy", "Azafata", 27)
tripulante1.asignar_horas(10)