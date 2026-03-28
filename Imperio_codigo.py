from enum import Enum

class EUbicacion(Enum):
    ENDOR = 1
    CUMULO_RAIMOS = 2
    NEBULOSA_KALIIDA = 3

class Nave:
    def __init__(self, nombre):
        self.nombre = nombre

class EstacionEspacial(Nave):
    def __init__(self, nombre, tripulacion):
        super().__init__(nombre)
        self.tripulacion = tripulacion

class Repuesto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

class Almacen:
    def __init__(self, nombre):
        self.nombre = nombre
        self.catalogo = []

    def agregarRepuesto(self, repuesto):
        self.catalogo.append(repuesto)

if __name__ == "__main__":
    almacen = Almacen("Endor")
    almacen.agregarRepuesto(Repuesto("Motor", 1000))