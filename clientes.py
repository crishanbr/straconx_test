from typing import List

from utilidades import clear_screen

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

  def eliminar_cliente(self, nombre):
    clear_screen()
    for i, cliente in enumerate(self.clientes):
      if cliente.nombre.lower() == nombre.lower():
        del self.clientes[i]
        print(f"Cliente '{nombre}' eliminado correctamente.")
        return
    print(f"Cliente '{nombre}' no encontrado.")
  
  def listar_clientes(self):
    for cliente in self.clientes:
      print(cliente)
  
  def buscar_cliente(self, nombre):
    clear_screen()
    for cliente in self.clientes:
      if cliente.nombre.lower() == nombre.lower():
        print(cliente)
        return
    print(f"Cliente '{nombre} no encontrado")