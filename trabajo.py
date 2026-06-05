class Gogeta:
    def __init__(self, poder, velocidad, tecnica, nivel_ki, tiempo_fusion):
        self.poder = poder
        self.velocidad = velocidad
        self.tecnica = tecnica
        self.nivel_ki = nivel_ki
        self.tiempo_fusion = tiempo_fusion

    def mostrar_poder(self):
        return f"Poder de Gogeta: {self.poder}"

    def estado_fusion(self):
        if self.tiempo_fusion > 10:
            return "La fusión sigue estable"
        else:
            return "La fusión está por terminar"

    def tecnica_especial(self):
        return f"Gogeta usa la técnica: {self.tecnica}"
    
gogeta1 = Gogeta(9000, 8500, "Big Bang Kamehameha", 8000, 15)
gogeta2 = Gogeta(12000, 9500, "Final Kamehameha", 10000, 8)
gogeta3 = Gogeta(15000, 11000, "Stardust Breaker", 12000, 20)

print("ATRIBUTOS DIRECTOS DE GOGETA1:")
print(gogeta1.poder)
print(gogeta1.velocidad)

print("----------------------------------------------------------")

print(gogeta1.mostrar_poder())
print(gogeta1.estado_fusion())
print(gogeta1.tecnica_especial())

print("----------------------------------------------------------")

print(gogeta2.mostrar_poder())
print(gogeta2.estado_fusion())
print(gogeta2.tecnica_especial())

print("----------------------------------------------------------")

print(gogeta3.mostrar_poder())
print(gogeta3.estado_fusion())
print(gogeta3.tecnica_especial())

print("----------------------------------------------------------")