from typing import List, Literal

from paises import buscar_pais
from utilidades import clear_screen

# Clase para definir la estructura de los clientes (nombre e identificador)
class Cliente:
  def __init__(self, nombre, identificador):
    self.nombre = nombre
    self.identificador = identificador
  
  # Método para mostrar de forma legible los datos del cliente
  def __str__(self):
    return f"Nombre: {self.nombre} | Identificador: {self.identificador}"

# Clase para definir la lista de clientes y las funciones de acciones para clientes
class ClientesCrud:
  def __init__(self):
    self.clientes: List[Cliente] = []

  # Función para añadir un nuevo cliente
  def agregar_cliente(self):
    nombre = ingresar_campo("Ingrese el nombre del cliente")
    identificador = ingresar_campo("Ingrese el identificador del cliente", "alnum")
    cliente = Cliente(nombre, identificador)
    self.clientes.append(cliente)
    clear_screen()
    print(f"Cliente {nombre} agregado exitosamente.")
    print("==================================")

  # Función para eliminar cliente
  def eliminar_cliente(self):
    nombre = ingresar_campo("Nombre del cliente a eliminar")
    clear_screen()
    for i, cliente in enumerate(self.clientes):
      if cliente.nombre.lower() == nombre.lower():
        del self.clientes[i]
        print(f"Cliente '{nombre}' eliminado correctamente.")
        print("==================================")
        return
    print(f"Cliente '{nombre}' no encontrado.")
    print("==================================")
  
  # Función para listar todos los clientes
  def listar_clientes(self):
    for cliente in self.clientes:
      print(cliente)
    print("==================================")
  
  def buscar_cliente(self):
    nombre = ingresar_campo("Nombre del cliente a buscar")
    clear_screen()
    for cliente in self.clientes:
      if cliente.nombre.lower() == nombre.lower():
        print(cliente)
        return
    print(f"Cliente '{nombre} no encontrado")
    print("==================================")

  # Función para determinar el país de un cliente por su identificador
  def determinar_pais(self):
    identificador = ingresar_campo("Ingrese el identificador del cliente", "alnum")
    cliente_encontrado = ""
    for cliente in self.clientes:
      if cliente.identificador == identificador:
        cliente_encontrado = cliente
        break
    clear_screen()

    if cliente_encontrado:
      pais = buscar_pais(cliente_encontrado.identificador)
      print(f"El cliente es de {pais}")
      print("==================================")
    else:
      print(f"No existe cliente con identificador {identificador}")
      print("==================================")

# Función reutilizabble para válidar los campos ingresados. Alpha para nombres y Alnum para identificador
def ingresar_campo(mensaje, tipo: Literal["alpha", "alnum"] = "alpha"):
  while True:
    campo = input(mensaje + ": ").strip()
    if not campo:
      print("Este campo no puede estar vacío.")
      continue
    
    if tipo == "alpha":
      if campo.replace(" ", "").isalpha():
        return campo
      print("Solo se permiten letras.")
    elif tipo == "alnum":
      if campo.isalnum():
        return campo
      print("Solo se permiten letras y números.")
