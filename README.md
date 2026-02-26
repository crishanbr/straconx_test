# Prueba técnica de Python para aplicar a Straconx

El proyecto es una aplicación de consola en python que permite gestionar clientes. La aplicación tiene las siguientes funcionalidades:

- Crear un nuevo cliente
- Eliminar un cliente
- Listar todos los clientes
- Buscar un cliente por su nombre
- Determinar el país de un cliente por su identificador

Tiene una clase `Cliente` que representa a un cliente y una clase `ClienteCrud` que se encarga de gestionar la lista de clientes. La aplicación utiliza un menú para interactuar con el usuario y realizar las diferentes operaciones.

## Cómo ejecutar la aplicación

1. Asegúrate de tener Python instalado en tu sistema. _Puedes descargarlo desde [python.org](https://www.python.org/downloads/)_.
2. Clona este repositorio con el siguiente comando:
   ```bash
   git clone https://github.com/crishanbr/straconx_test.git
   ```
3. Navega al directorio del proyecto:
   ```bash
   cd straconx_test
   ```
4. Ejecuta la aplicación con el siguiente comando:
   ```bash
   python main.py
   ```

## Cómo usar la aplicación

Una vez que ejecutes la aplicación, verás un menú con las siguientes opciones:

```bash
=== Gestión de Clientes | Menú ===
1.- Agregar cliente
2.- Eliminar cliente
3.- Listar clientes
4.- Buscar cliente por nombre
5.- Determinar país de un cliente
6.- Salir
==================================
Seleccione una opción (1-6):
```
Puedes seleccionar una opción ingresando el número correspondiente y siguiendo las instrucciones que se te presenten. 

### Ejemplo de uso: 1.- Agregar cliente
Si seleccionas la opción 1 para agregar un cliente, se te pedirá que ingreses el nombre y el identificador del cliente. Por ejemplo:

```bash
Ingrese el nombre del cliente: Juan Pérez
Ingrese el identificador del cliente: EC2026
```
```bash
Ingrese el nombre del cliente: María Gómez
Ingrese el identificador del cliente: AR487896
```
El nombre solo acepta letras y espacios, mientras que el identificador debe seguir el formato de dos letras mayúsculas (Código del país) seguidas de dígitos.

### Ejemplo de uso: 2.- Eliminar cliente
Si seleccionas la opción 2 para eliminar un cliente, se te pedirá que ingreses el nombre del cliente que deseas eliminar. Por ejemplo:

```bash
Nombre del cliente a eliminar: Juan Pérez

# Resultado:
Cliente 'Juan Pérez' eliminado correctamente.
==================================
```

### Ejemplo de uso: 3.- Listar clientes
Si seleccionas la opción 3 para listar los clientes, verás una lista de todos los clientes registrados en la aplicación. Por ejemplo:

```bash
Nombre: María Gómez | Identificador: AR487896
Nombre: Juan Pérez | Identificador: EC2026
==================================

Menu...
```

### Ejemplo de uso: 4.- Buscar cliente por nombre
Si seleccionas la opción 4 para buscar un cliente por su nombre, se te pedirá que ingreses el nombre del cliente que deseas buscar. Por ejemplo:

```bash
Nombre del cliente a buscar:: Juan Pérez

# Resultado:
Nombre: Juan Pérez | Identificador: EC2026
```

### Ejemplo de uso: 5.- Determinar país de un cliente
Si seleccionas la opción 5 para determinar el país de un cliente, se te pedirá que ingreses el identificador del cliente. Por ejemplo:

```bash
Ingrese el identificador del cliente: AR487896

# Resultado:
El cliente es de Argentina
==================================
```

---
Prueba técnica realizada por Cristhofer Baque para [Straconx](https://www.straconx.com/) el 25/2/2025.