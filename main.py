# Sistema de Gestion de Inventarios
# Punto de entrada del programa - Menu interactivo en consola
# Universidad Estatal Amazonica - Programacion Orientada a Objetos

from modelos.producto import Producto
from servicios.inventario import Inventario


def mostrar_menu():
    """Muestra el menu principal del sistema."""
    print("\n" + "=" * 50)
    print("   SISTEMA DE GESTION DE INVENTARIOS")
    print("=" * 50)
    print("1. Agregar producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto")
    print("5. Listar inventario")
    print("6. Salir")
    print("=" * 50)


def agregar_producto(inventario):
    """Solicita datos y agrega un nuevo producto al inventario."""
    print("\n--- AGREGAR PRODUCTO ---")

    try:
        id = int(input("Ingrese el ID del producto: "))
        nombre = input("Ingrese el nombre del producto: ")
        cantidad = int(input("Ingrese la cantidad: "))
        precio = float(input("Ingrese el precio: "))

        # Validar que los valores sean positivos
        if cantidad < 0 or precio < 0:
            print("Error: La cantidad y el precio deben ser valores positivos.")
            return

        # Crear el producto y agregarlo al inventario
        producto = Producto(id, nombre, cantidad, precio)

        if inventario.agregar_producto(producto):
            print(f"Producto '{nombre}' agregado exitosamente.")
        else:
            print(f"Error: Ya existe un producto con el ID {id}.")

    except ValueError:
        print("Error: Ingrese valores validos (numeros para ID, cantidad y precio).")


def eliminar_producto(inventario):
    """Solicita un ID y elimina el producto correspondiente."""
    print("\n--- ELIMINAR PRODUCTO ---")

    try:
        id = int(input("Ingrese el ID del producto a eliminar: "))

        if inventario.eliminar_producto(id):
            print(f"Producto con ID {id} eliminado exitosamente.")
        else:
            print(f"Error: No se encontro un producto con el ID {id}.")

    except ValueError:
        print("Error: El ID debe ser un numero entero.")


def actualizar_producto(inventario):
    """Solicita un ID y actualiza cantidad y/o precio del producto."""
    print("\n--- ACTUALIZAR PRODUCTO ---")

    try:
        id = int(input("Ingrese el ID del producto a actualizar: "))

        # Verificar si el producto existe
        producto = inventario.obtener_producto_por_id(id)
        if producto is None:
            print(f"Error: No se encontro un producto con el ID {id}.")
            return

        print(f"Producto encontrado: {producto}")
        print("Deje en blanco si no desea modificar el valor.")

        # Solicitar nuevos valores
        cantidad_input = input("Nueva cantidad: ")
        precio_input = input("Nuevo precio: ")

        # Procesar los valores ingresados
        nueva_cantidad = int(cantidad_input) if cantidad_input else None
        nuevo_precio = float(precio_input) if precio_input else None

        # Validar valores positivos
        if nueva_cantidad is not None and nueva_cantidad < 0:
            print("Error: La cantidad debe ser un valor positivo.")
            return
        if nuevo_precio is not None and nuevo_precio < 0:
            print("Error: El precio debe ser un valor positivo.")
            return

        if inventario.actualizar_producto(id, nueva_cantidad, nuevo_precio):
            print("Producto actualizado exitosamente.")

    except ValueError:
        print("Error: Ingrese valores numericos validos.")


def buscar_producto(inventario):
    """Busca productos por nombre (coincidencias parciales)."""
    print("\n--- BUSCAR PRODUCTO ---")

    nombre = input("Ingrese el nombre a buscar: ")

    if not nombre:
        print("Error: Debe ingresar un texto para buscar.")
        return

    resultados = inventario.buscar_por_nombre(nombre)

    if resultados:
        print(f"\nSe encontraron {len(resultados)} producto(s):")
        for producto in resultados:
            print(producto)
    else:
        print(f"No se encontraron productos con el nombre '{nombre}'.")


def listar_inventario(inventario):
    """Muestra todos los productos registrados en el inventario."""
    print("\n--- LISTADO DE INVENTARIO ---")

    productos = inventario.listar_productos()

    if productos:
        print(f"Total de productos: {len(productos)}\n")
        for producto in productos:
            print(producto)
    else:
        print("El inventario esta vacio.")


def main():
    """Funcion principal - Ejecuta el bucle del menu."""
    # Crear instancia del inventario
    inventario = Inventario()

    print("\nBienvenido al Sistema de Gestion de Inventarios")

    # Bucle principal del programa
    while True:
        mostrar_menu()

        try:
            opcion = input("Seleccione una opcion: ")

            if opcion == "1":
                agregar_producto(inventario)
            elif opcion == "2":
                eliminar_producto(inventario)
            elif opcion == "3":
                actualizar_producto(inventario)
            elif opcion == "4":
                buscar_producto(inventario)
            elif opcion == "5":
                listar_inventario(inventario)
            elif opcion == "6":
                print("\nGracias por usar el sistema. Hasta pronto!")
                break
            else:
                print("Opcion no valida. Por favor seleccione una opcion del 1 al 6.")

        except Exception as e:
            print(f"Error inesperado: {e}")


# Punto de entrada del programa
if __name__ == "__main__":
    main()