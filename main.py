from clientes import ClientesCrud
from utilidades import clear_screen

# instancia de la clase para acceder a las funciones y a la lista de clientes
crud = ClientesCrud()

# Función para mostrar el menú de opciones del script
def mostrar_menu():
  print("\n=== Gestión de Clientes | Menú ===")
  print("1.- Agregar cliente")
  print("2.- Eliminar cliente")
  print("3.- Listar clientes")
  print("4.- Buscar cliente por nombre")
  print("5.- Determinar país de un cliente")
  print("6.- Salir")
  print("==================================")
  print("Seleccione una opción (1-6): ", end="")

# Función primcipal para mostrar el menú y navegar entre las opciones
def main():
  while True:
    mostrar_menu()
    opcion = input()

    if opcion == "1":
      clear_screen()
      crud.agregar_cliente()
    elif opcion == "2":
      clear_screen()
      nombre = input("Nombre del cliente a eliminar: ")
      crud.eliminar_cliente(nombre)
    elif opcion == "3":
      clear_screen()
      crud.listar_clientes()
    elif opcion == "4":
      clear_screen()
      nombre = input("Nombre del cliente a buscar: ")
      crud.buscar_cliente(nombre)
    elif opcion == "5":
      clear_screen()
      crud.determinar_pais()
    elif opcion == "6":
      clear_screen()
      print("Saliendo del programa. ¡Hasta luego!")
      break
    else:
      clear_screen()
      print("Opción no válida. Por favor, seleccione una opción del 1 al 6.")

if __name__ == "__main__":
  main()