from enum import Enum
from abc import ABCMeta, abstractmethod

# ==========================================
# EXCEPCIONES
# ==========================================
class StockInsuficienteError(Exception):
    """Excepción lanzada cuando no hay stock suficiente."""
    pass

class ElementoNoEncontradoError(Exception):
    """Excepción lanzada cuando no se encuentra un usuario, nave o repuesto."""
    pass

# ==========================================
# ENUMERACIONES
# ==========================================
class EUbicacion(Enum):
    ENDOR = 1
    CUMULO_RAIMOS = 2
    NEBULOSA_KALIIDA = 3

class EClaseNave(Enum):
    EJECUTOR = 1
    ECLIPSE = 2
    SOBERANO = 3

# ==========================================
# JERARQUÍA DE USUARIOS
# ==========================================
class Usuario(metaclass=ABCMeta):
    def __init__(self, id: int, nombre: str):
        self.id_usuario = id
        self.nombre = nombre
        
    @abstractmethod
    def devuelveDatos(self):
        pass

class Comandante(Usuario):
    def __init__(self, id: int, nombre: str):
        super().__init__(id, nombre)
        
    def devuelveDatos(self):
        return f"Comandante: {self.nombre} (ID: {self.id_usuario})"

class Operario(Usuario):
    def __init__(self, id_usuario: int, nombre: str):
        super().__init__(id_usuario, nombre)
        
    def devuelveDatos(self):
        return f"Operario: {self.nombre} (ID: {self.id_usuario})"

# ==========================================
# JERARQUÍA DE NAVES
# ==========================================
class UnidadCombate(metaclass=ABCMeta):
    def __init__(self, identificador_combate: str, clave_transmision: int):
        self.identificador_combate = identificador_combate
        self.clave_transmision = clave_transmision

    @abstractmethod
    def devuelveDatos(self):
        pass

# Nave hereda de UnidadCombate e implementa devuelveDatos
class Nave(UnidadCombate):
    def __init__(self, identificador_combate: str, clave_transmision: int, nombre: str):
        super().__init__(identificador_combate, clave_transmision)
        self.nombre = nombre
        self.catalogo_repuestos = []

    def devuelveDatos(self):
        return f"Nave: {self.nombre} [ID Combate: {self.identificador_combate}]"

# Hereda de Nave
class EstacionEspacial(Nave):
    def __init__(self, identificador_combate: str, clave_transmision: int, nombre: str, tripulacion: int, pasaje: int, ubicacion: EUbicacion):
        super().__init__(identificador_combate, clave_transmision, nombre)
        self.tripulacion = tripulacion
        self.pasaje = pasaje
        self.ubicacion = ubicacion

# Hereda de Nave
class NaveEstelar(Nave):
    def __init__(self, identificador_combate: str, clave_transmision: int, nombre: str, tripulacion: int, pasaje: int, clase: EClaseNave):
        super().__init__(identificador_combate, clave_transmision, nombre)
        self.tripulacion = tripulacion
        self.pasaje = pasaje
        self.clase = clase

# Hereda de Nave
class CazaEstelar(Nave):
    def __init__(self, identificador_combate: str, clave_transmision: int, nombre: str, dotacion: int):
        super().__init__(identificador_combate, clave_transmision, nombre)
        self.dotacion = dotacion

# ==========================================
# GESTIÓN DE INVENTARIO
# ==========================================
class Repuesto:
    def __init__(self, nombre: str, proveedor: str, precio: float, cantidad_inicial: int):
        self.nombre = nombre
        self.proveedor = proveedor
        self.precio = precio
        self.__cantidad = cantidad_inicial 

    def get_cantidad(self) -> int:
        return self.__cantidad

    def set_cantidad(self, nueva_cantidad: int):
        self.__cantidad = nueva_cantidad

    def añadirStock(self, cantidad: int):
        self.__cantidad += cantidad

    def quitarStock(self, cantidad: int):
        if cantidad < 0:
            # Desencadenamos la excepción
            raise ValueError("Error: La cantidad a retirar no puede ser negativa.")
            
        if cantidad <= self.__cantidad:
            self.__cantidad -= cantidad
        else:
            # Desencadenamos la excepción
            raise StockInsuficienteError(f"Error: Solo quedan {self.__cantidad} uds de {self.nombre}.")    
        
class Almacen:
    def __init__(self, nombre: str, ubicacion: str):
        self.nombre = nombre
        self.ubicacion = ubicacion
        self.catalogo_repuestos = [] 

    def agregarRepuesto(self, repuesto: Repuesto):
        for r in self.catalogo_repuestos:
            if r.nombre == repuesto.nombre:
                print(f"El repuesto {repuesto.nombre} ya existe en el almacén.")
                return
        self.catalogo_repuestos.append(repuesto)
        
    def buscarRepuesto(self, nombre: str):
        for repuesto in self.catalogo_repuestos:
            if repuesto.nombre == nombre:
                return repuesto
        return None

# ==========================================
# CLASE GESTORA CENTRAL
# ==========================================
class Milmperio:
    def __init__(self):
        self.nombre = "Sistema de Gestión Milmperio"
        self._almacenes = []
        self._usuarios = []
        self._naves = []

    def altaUsuario(self, usuario: Usuario):
        self._usuarios.append(usuario)

    def altaAlmacen(self, almacen: Almacen):
        self._almacenes.append(almacen)

    def altaNave(self, nave: Nave):
        self._naves.append(nave)

    def listadoUsuarios(self):
        print("LISTADO DE USUARIOS:")
        for u in self._usuarios:
            print(f"\t{u.devuelveDatos()}")
        print()

    def adquirirRepuesto(self, nombre_comandante: str, nombre_repuesto: str, cantidad: int, nombre_almacen: str):
        comandante_valido = False # Comprobar que el comandante existe en el sistema
        for u in self._usuarios:
            # Verificamos que se llama así y que es de la clase Comandante
            if u.nombre == nombre_comandante and isinstance(u, Comandante):
                comandante_valido = True
                break
                    
        if not comandante_valido:
            # Desencadenamos la excepcion
            raise ElementoNoEncontradoError(f"Comandante {nombre_comandante} no encontrado.")
        
        # Si el comandante es válido, procedemos con el almacén
        for almacen in self._almacenes:
            if almacen.nombre == nombre_almacen:
                repuesto = almacen.buscarRepuesto(nombre_repuesto)
                if repuesto:
                    print(f"El Comandante {nombre_comandante} intenta adquirir {cantidad} uds de {nombre_repuesto}.")
                    
                    # Al llamar a quitarStock, puede saltar StockInsuficienteError o ValueError
                    repuesto.quitarStock(cantidad) 
                    
                    print(f"¡Compra exitosa! Stock restante: {repuesto.get_cantidad()}")
                    return
                
                # Si entra al almacén pero el repuesto no existe, lanzamos error
                raise ElementoNoEncontradoError(f"Repuesto {nombre_repuesto} no encontrado.")
        
        # Si el bucle de almacenes termina y nunca hizo 'return', es que no existe el almacén
        raise ElementoNoEncontradoError(f"Almacén {nombre_almacen} no encontrado.")
    
    def reponerRepuesto(self, nombre_operario: str, nombre_repuesto: str, cantidad: int, nombre_almacen: str):
        operario_valido = False # Comprobamos que el operario existe 
        for u in self._usuarios:
            if u.nombre == nombre_operario and isinstance(u, Operario):
                operario_valido = True
                break
                    
        if not operario_valido:
            raise ElementoNoEncontradoError(f"Operario <{nombre_operario}> no encontrado o sin permisos.")
        
        # Búsqueda del almacén y repuesto
        for almacen in self._almacenes:
            if almacen.nombre == nombre_almacen:
                repuesto = almacen.buscarRepuesto(nombre_repuesto)
                if repuesto:
                    print(f"El Operario {nombre_operario} repone {cantidad} uds de {nombre_repuesto}.")
                    
                    # Llamamos a añadirStock
                    if cantidad < 0:
                        raise ValueError("Error: No puedes reponer una cantidad negativa.")
                    repuesto.añadirStock(cantidad) 
                    
                    print(f"¡Reposición exitosa! Stock actual: {repuesto.get_cantidad()}")
                    return
                
                raise ElementoNoEncontradoError(f"Repuesto {nombre_repuesto} no encontrado en este almacén.")
        
        raise ElementoNoEncontradoError(f"Almacén {nombre_almacen} no encontrado en el sistema.")

# ==========================================
# EJEMPLOS DE EJECUCIÓN 
# ==========================================

if __name__ == "__main__":
    # Creamos el sistema gestor principal
    sistema = Milmperio()
    
    # Damos de alta usuarios
    sistema.altaUsuario(Comandante(1, "David"))
    sistema.altaUsuario(Operario(2, "Alberto"))
    
    # Damos de alta un almacén y le metemos repuestos
    almacen_endor = Almacen("Almacen Endor", "Luna de Endor")
    almacen_endor.agregarRepuesto(Repuesto("Escudo", "KaliidaTech", 5000.0, 10))
    almacen_endor.agregarRepuesto(Repuesto("Motor", "RaimosMotor", 15000.0, 2))
    sistema.altaAlmacen(almacen_endor)
    
    # Damos de alta naves
    sistema.altaNave(NaveEstelar("EXE-001", 12345, "Ejecutor", 280000, 38000, EClaseNave.EJECUTOR))
    
    # Probamos las funciones del sistema
    sistema.listadoUsuarios()
    
    try:
        # Esto funcionará
        sistema.adquirirRepuesto("David", "Escudo", 3, "Almacen Endor")
        
        # Esto lanzará ElementoNoEncontradoError
        sistema.adquirirRepuesto("Pedro", "Escudo", 1, "Almacen Endor")
    except ElementoNoEncontradoError as e:
        print(f"Operación cancelada (Faltan datos) -> {e}")
    except StockInsuficienteError as e:
        print(f"Operación cancelada (Falta stock) -> {e}")
    except ValueError as e:
        print(f"Operación cancelada (Valor inválido) -> {e}")

    try:
        # Esto funcionará
        sistema.reponerRepuesto("Alberto", "Escudo", 5, "Almacen Endor")
        
        # Esto lanzará ElementoNoEncontradoError
        sistema.reponerRepuesto("Luis", "Escudo", 1, "Almacen Endor")
        
    except ElementoNoEncontradoError as e:
        print(f"Operación cancelada (Faltan datos) -> {e}")
    except StockInsuficienteError as e:
        print(f"Operación cancelada (Falta stock) -> {e}")
    except ValueError as e:
        print(f"Operación cancelada (Valor inválido) -> {e}")