# ===== CLASE 1 =====
class Producto:
    def __init__(self, nombre, categoria, marca, codigo, proveedor):
        self.nombre = nombre
        self.categoria = categoria
        self.marca = marca
        self.codigo = codigo
        self.proveedor = proveedor
        self.__stock = 0
        self.__precio = 0

    def get_stock(self):
        return self.__stock

    def get_precio(self):
        return self.__precio

    def set_stock(self, stock):
        if stock >= 0:
            self.__stock = stock

    def set_precio(self, precio):
        if precio > 0:
            self.__precio = precio


# ===== CLASE 2 =====
class Empleado:
    def __init__(self, nombre, cargo, area, jornada, antiguedad):
        self.nombre = nombre
        self.cargo = cargo
        self.area = area
        self.jornada = jornada
        self.antiguedad = antiguedad
        self.__salario = 0
        self.__rut = ""

    def get_salario(self):
        return self.__salario

    def get_rut(self):
        return self.__rut

    def set_salario(self, salario):
        if salario > 0:
            self.__salario = salario

    def set_rut(self, rut):
        if "-" in rut:
            self.__rut = rut


# ===== CLASE 3 =====
class Cuenta:
    def __init__(self, nombre, banco, tipo, moneda, rut):
        self.nombre = nombre
        self.banco = banco
        self.tipo = tipo
        self.moneda = moneda
        self.rut = rut
        self.__saldo = 0
        self.__clave = "1234"

    def get_saldo(self):
        return self.__saldo

    def get_clave(self):
        return self.__clave

    def set_saldo(self, saldo):
        if saldo >= 0:
            self.__saldo = saldo

    def set_clave(self, clave):
        if len(clave) >= 4:
            self.__clave = clave


# ===== CLASE 4 =====
class Transaccion:
    def __init__(self, tipo, fecha, descripcion, origen, destino):
        self.tipo = tipo
        self.fecha = fecha
        self.descripcion = descripcion
        self.origen = origen
        self.destino = destino
        self.__monto = 0
        self.__estado = "pendiente"

    def get_monto(self):
        return self.__monto

    def get_estado(self):
        return self.__estado

    def set_monto(self, monto):
        if monto > 0:
            self.__monto = monto

    def set_estado(self, estado):
        if estado in ["pendiente", "completado", "rechazado"]:
            self.__estado = estado


# ===== CLASE 5 =====
class Reserva:
    def __init__(self, cliente, habitacion, inicio, fin, tipo):
        self.cliente = cliente
        self.habitacion = habitacion
        self.inicio = inicio
        self.fin = fin
        self.tipo = tipo
        self.__precio = 0
        self.__estado = "activa"

    def get_precio(self):
        return self.__precio

    def get_estado(self):
        return self.__estado

    def set_precio(self, precio):
        if precio > 0:
            self.__precio = precio

    def set_estado(self, estado):
        if estado in ["activa", "cancelada", "finalizada"]:
            self.__estado = estado


# ===== PRUEBA (SIN BUCLE) =====
print("PRUEBA")

p = Producto("Laptop", "Tec", "HP", "1", "Prov")
p.set_stock(10)
p.set_stock(-1)  # no cambia
