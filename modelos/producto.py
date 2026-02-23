# Clase Producto - Representa un producto del inventario
# Universidad Estatal Amazonica - Programacion Orientada a Objetos

class Producto:
    """
    Clase que representa un producto del inventario.
    Atributos: id, nombre, precio, cantidad, descripcion
    """
    
    def __init__(self, id, nombre, precio, cantidad, descripcion=""):
        """
        Constructor de la clase Producto.
        
        Args:
            id: Identificador único del producto
            nombre: Nombre del producto
            precio: Precio unitario del producto
            cantidad: Cantidad disponible en el inventario
            descripcion: Descripción del producto (opcional)
        """
        self.__id = id
        self.__nombre = nombre
        self.__precio = precio
        self.__cantidad = cantidad
        self.__descripcion = descripcion
    
    def get_id(self):
        """Retorna el ID del producto."""
        return self.__id
    
    def get_nombre(self):
        """Retorna el nombre del producto."""
        return self.__nombre
    
    def get_precio(self):
        """Retorna el precio del producto."""
        return self.__precio
    
    def get_cantidad(self):
        """Retorna la cantidad del producto."""
        return self.__cantidad
    
    def get_descripcion(self):
        """Retorna la descripción del producto."""
        return self.__descripcion
    
    def set_nombre(self, nombre):
        """Establece el nombre del producto."""
        self.__nombre = nombre
    
    def set_precio(self, precio):
        """Establece el precio del producto."""
        if precio > 0:
            self.__precio = precio
        else:
            raise ValueError("El precio debe ser mayor a 0")
    
    def set_cantidad(self, cantidad):
        """Establece la cantidad del producto."""
        if cantidad >= 0:
            self.__cantidad = cantidad
        else:
            raise ValueError("La cantidad no puede ser negativa")
    
    def set_descripcion(self, descripcion):
        """Establece la descripción del producto."""
        self.__descripcion = descripcion
    
    def __str__(self):
        """Representación en string del producto."""
        return f"ID: {self.__id} | Nombre: {self.__nombre} | Precio: ${self.__precio:.2f} | Cantidad: {self.__cantidad} | Descripción: {self.__descripcion}"
    
    def __repr__(self):
        """Representación técnica del producto."""
        return f"Producto(id={self.__id}, nombre='{self.__nombre}', precio={self.__precio}, cantidad={self.__cantidad})"
