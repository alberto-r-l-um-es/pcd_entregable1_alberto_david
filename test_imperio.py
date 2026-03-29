import pytest
from Imperio_codigo import (Repuesto, Milmperio, Comandante, Almacen, 
                     StockInsuficienteError, ElementoNoEncontradoError)

# Comprobar funcionamiento normal
def test_añadir_stock():
    motor = Repuesto("Motor", "EndorMotor", 15000.0, 2)
    motor.añadirStock(3)
    assert motor.get_cantidad() == 5 # Si da 5 es correcto

# Comprobando el ValueError
def test_raises_exception_on_negative_value():
    canon = Repuesto("Cañon", "KaliidaWars", 1500.0, 5)
    with pytest.raises(ValueError):
        # Quitamos una cantidad negativa para que salte el error
        canon.quitarStock(-2) 

# Comprobando el StockInsuficienteError
def test_raises_exception_on_insufficient_stock():
    bateria = Repuesto("Bateria", "EndorTech", 100.0, 2)
    with pytest.raises(StockInsuficienteError):
        # Quitamos mas cantidad de la que hay disponible
        bateria.quitarStock(5) 

# Comprobamos el error de ElementoNoEncontrado
def test_raises_exception_on_missing_element():
    sistema = Milmperio()
    with pytest.raises(ElementoNoEncontradoError):
        # Intentamos comprar con un comandante que no existe
        sistema.adquirirRepuesto("David", "Motor", 1, "Almacen 3") 