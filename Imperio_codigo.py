from enum import Enum
from abc import ABCMeta, abstractmethod

class EUbicacion(Enum):
    ENDOR = 1
    CUMULO_RAIMOS = 2
    NEBULOSA_KALIIDA = 3

class Usuario(metaclass=ABCMeta):
    def __init__(self, id_usuario, nombre):
        self.id_usuario = id_usuario
        self.nombre = nombre

    @abstractmethod
    def devuelveDatos(self):
        pass

class Comandante(Usuario):
    def devuelveDatos(self):
        return f"{self.nombre}"

class UnidadCombate(metaclass=ABCMeta):
    def __init__(self, identificador, clave):
        self.identificador = identificador
        self.clave = clave

class Nave(UnidadCombate):
    def __init__(self, identificador, clave, nombre):
        super().__init__(identificador, clave)
        self.nombre = nombre

class Repuesto:
    def __init__(self, nombre, proveedor, precio, cantidad):
        self.nombre = nombre
        self.proveedor = proveedor
        self.precio = precio
        self.__cantidad = cantidad

    def get_cantidad(self):
        return self.__cantidad

    def quitarStock(self, cantidad):
        if cantidad <= self.__cantidad:
            self.__cantidad -= cantidad

class Almacen:
    def __init__(self, nombre):
        self.nombre = nombre
        self.catalogo = []

    def agregarRepuesto(self, repuesto):
        self.catalogo.append(repuesto)

    def buscarRepuesto(self, nombre):
        for r in self.catalogo:
            if r.nombre == nombre:
                return r
        return None

class Milmperio:
    def __init__(self):
        self.almacenes = []
        self.usuarios = []

    def adquirirRepuesto(self, nombre, repuesto, cantidad):
        print("Compra realizada")