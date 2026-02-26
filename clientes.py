from typing import List

class Cliente:
  def __init__(self, nombre, identidad):
    self.nombre = nombre
    self.identidad = identidad
  
  def __str__(self):
    return f"Nombre: {self.nombre} | Identidad: {self.identidad}"
  
class ClientesCrud:
  def __init__(self):
    self.clientes: List[Cliente] = []

  def agregar_cliente(self):
    nombre = input("Ingrese el nombre del cliente: ")
    identidad = input("Ingrese la identidad del cliente: ")
    cliente = Cliente(nombre, identidad)
    self.clientes.append(cliente)
    print("Cliente agregado exitosamente.")