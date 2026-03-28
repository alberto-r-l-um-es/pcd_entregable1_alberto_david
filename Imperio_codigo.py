from enum import Enum
from abc import ABCMeta, abstractmethod

class EUbicacion(Enum):
    ENDOR = 1
    CUMULO_RAIMOS = 2
    NEBULOSA_KALIIDA = 3

class Usuario(metaclass=ABCMeta):
    def __init__(self, nombre):
        self.nombre = nombre

    @abstractmethod
    def devuelveDatos(self):
        pass

class Comandante(Usuario):
    def devuelveDatos(self):
        return self.nombre

class UnidadCombate(metaclass=ABCMeta):
    def __init__(self, id):
        self.id = id

class Nave(UnidadCombate):
    def __init__(self, id, nombre):
        super().__init__(id)
        self.nombre = nombre

class Repuesto:
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

class Almacen:
    def __init__(self, nombre):
        self.nombre = nombre
        self.catalogo = []

    def buscarRepuesto(self, nombre):
        for r in self.catalogo:
            if r.nombre == nombre:
                return r
        return None