from typing import List

from paises import buscar_pais
from utilidades import clear_screen

# Clase para definir la estructura de los clientes (nombre e identificador)
class Cliente:
  def __init__(self, nombre, identidad):
    self.nombre = nombre
    self.identidad = identidad
  
  # Método para mostrar de forma legible los datos del cliente
  def __str__(self):
    return f"Nombre: {self.nombre} | Identificador: {self.identidad}"

# Clase para definir la lista de clientes y las funciones de acciones para clientes
class ClientesCrud:
  def __init__(self):
    self.clientes: List[Cliente] = []

  # Función para añadir un nuevo cliente
  def agregar_cliente(self):
    nombre = input("Ingrese el nombre del cliente: ")
    identidad = input("Ingrese la identidad del cliente: ")
    cliente = Cliente(nombre, identidad)
    self.clientes.append(cliente)
    print("Cliente agregado exitosamente.")

  # Función para eliminar cliente
  def eliminar_cliente(self, nombre):
    clear_screen()
    for i, cliente in enumerate(self.clientes):
      if cliente.nombre.lower() == nombre.lower():
        del self.clientes[i]
        print(f"Cliente '{nombre}' eliminado correctamente.")
        return
    print(f"Cliente '{nombre}' no encontrado.")
  
  # Función para listar todos los clientes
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

  # Función para determinar el país de un cliente por su identificador
  def determinar_pais(self):
    clear_screen()
    identidad: str = input("Ingrese el identificador del cliente: ")
    cliente = ""
    for cliente in self.clientes:
      if cliente.identidad == identidad:
        cliente = cliente.identidad
        break

    if cliente:
      pais = buscar_pais(cliente.identidad)
      print(f"El cliente es de {pais}")
    else:
      print("No se pudo determinar el pais.")