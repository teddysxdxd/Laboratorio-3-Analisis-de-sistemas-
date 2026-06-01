"""
Modelo de Producto - Almacenado en MongoDB
"""
from bson import ObjectId
from typing import Optional, Dict, Any


class Producto:
    """
    Representa un Producto en el sistema.
    Se almacena en MongoDB.
    """
    
    def __init__(self, nombre: str, descripcion: str, precio: float, 
                 stock: int, id: Optional[str] = None):
        self.id = str(id) if id else str(ObjectId())
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio = precio
        self.stock = stock
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte el producto a un diccionario para almacenar en MongoDB"""
        return {
            '_id': ObjectId(self.id) if isinstance(self.id, str) else self.id,
            'nombre': self.nombre,
            'descripcion': self.descripcion,
            'precio': self.precio,
            'stock': self.stock
        }
    
    def to_json(self) -> Dict[str, Any]:
        """Convierte el producto a un diccionario JSON serializable"""
        return {
            'id': self.id,
            'nombre': self.nombre,
            'descripcion': self.descripcion,
            'precio': self.precio,
            'stock': self.stock
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Producto':
        """Crea un Producto a partir de un diccionario de MongoDB"""
        id_value = str(data.get('_id')) if '_id' in data else data.get('id')
        return cls(
            nombre=data.get('nombre'),
            descripcion=data.get('descripcion'),
            precio=data.get('precio'),
            stock=data.get('stock'),
            id=id_value
        )
    
    def __repr__(self) -> str:
        return f"Producto(id={self.id}, nombre={self.nombre}, precio={self.precio})"
