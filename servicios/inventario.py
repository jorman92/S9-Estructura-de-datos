# Clase Inventario - Gestiona la coleccion de productos
# Contiene la logica de las operaciones del inventario

class Inventario:
    """
    Clase que representa el inventario de productos.
    Atributos: productos (lista de objetos Producto)
    """
    def __init__(self):
        """
        Constructor de la clase Inventario.
        Inicializa la lista de productos vacía.
        """
        self.productos = []
    
    def agregar_producto(self, producto):
        """
        Método para agregar un producto al inventario.
        Recibe un objeto Producto y lo agrega a la lista de productos.
        """
        # Verificar si el ID ya existe en el inventario
        for p in self.productos:
            if p.get_id() == producto.get_id():
                return False  # ID repetido, no se puede agregar
        
        self.productos.append(producto)
        return True  # Producto agregado exitosamente
    
    def eliminar_producto(self, id):
        """
        Elimina un producto del inventario por su ID.
        Retorna True si se elimino, False si no se encontro el producto.
        """
        for i, p in enumerate(self.productos):
            if p.get_id() == id:
                self.productos.pop(i)
                return True  # Producto eliminado exitosamente
        return False  # Producto no encontrado
    
    def actualizar_producto(self, id, nueva_cantidad=None, nuevo_precio=None):
        """
        Actualiza la cantidad y/o precio de un producto por su ID.
        Retorna True si se actualizo, False si no se encontro el producto.
        """
        for p in self.productos:
            if p.get_id() == id:
                # Actualizar solo los valores proporcionados
                if nueva_cantidad is not None:
                    p.set_cantidad(nueva_cantidad)
                if nuevo_precio is not None:
                    p.set_precio(nuevo_precio)
                return True
        return False  # Producto no encontrado
    
    def buscar_por_nombre(self, nombre):
        """
        Busca productos por nombre (permite coincidencias parciales).
        Retorna una lista con los productos que coinciden.
        """
        resultados = []
        nombre_buscar = nombre.lower()  # Convertir a minusculas para busqueda
        
        for p in self.productos:
            # Buscar coincidencia parcial (nombre contiene el texto buscado)
            if nombre_buscar in p.get_nombre().lower():
                resultados.append(p)
        return resultados
    
    def listar_productos(self):
        """
        Retorna la lista completa de productos del inventario.
        """
        return self.productos
    
    def obtener_producto_por_id(self, id):
        """
        Busca y retorna un producto por su ID.
        Retorna None si no se encuentra.
        """
        for p in self.productos:
            if p.get_id() == id:
                return p
        return None
    