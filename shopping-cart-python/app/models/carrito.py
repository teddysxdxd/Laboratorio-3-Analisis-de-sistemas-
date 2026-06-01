"""
Modelos de Carrito y ItemCarrito - Almacenados en Redis
"""
import json
from typing import Optional, Dict, Any, List
from datetime import datetime


class ItemCarrito:
    """
    Representa un item en el carrito de compras.
    """
    
    def __init__(self, producto_id: str, nombre: str, precio: float, 
                 cantidad: int, subtotal: float):
        self.producto_id = producto_id
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        self.subtotal = subtotal
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte el item a un diccionario"""
        return {
            'producto_id': self.producto_id,
            'nombre': self.nombre,
            'precio': self.precio,
            'cantidad': self.cantidad,
            'subtotal': self.subtotal
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'ItemCarrito':
        """Crea un ItemCarrito a partir de un diccionario"""
        return cls(
            producto_id=data.get('producto_id'),
            nombre=data.get('nombre'),
            precio=data.get('precio'),
            cantidad=data.get('cantidad'),
            subtotal=data.get('subtotal')
        )
    
    def __repr__(self) -> str:
        return f"ItemCarrito(producto_id={self.producto_id}, cantidad={self.cantidad})"


class Carrito:
    """
    Representa un Carrito de compras.
    Se almacena en Redis.
    """
    
    def __init__(self, carrito_id: Optional[str] = None, 
                 session_id: Optional[str] = None):
        self.id = carrito_id or self._generate_id()
        self.session_id = session_id
        self.items: List[ItemCarrito] = []
        self.total = 0.0
        self.created_at = datetime.now().isoformat()
        self.updated_at = datetime.now().isoformat()
    
    @staticmethod
    def _generate_id() -> str:
        """Genera un ID único para el carrito"""
        import uuid
        return str(uuid.uuid4())
    
    def agregar_item(self, item: ItemCarrito) -> None:
        """Agrega un item al carrito o actualiza su cantidad si ya existe"""
        # Buscar si el producto ya existe
        item_existente = next(
            (i for i in self.items if i.producto_id == item.producto_id), 
            None
        )
        
        if item_existente:
            # Actualizar cantidad y subtotal
            item_existente.cantidad += item.cantidad
            item_existente.subtotal = item_existente.cantidad * item_existente.precio
        else:
            # Agregar nuevo item
            self.items.append(item)
        
        self._actualizar_total()
        self.updated_at = datetime.now().isoformat()
    
    def _actualizar_total(self) -> None:
        """Calcula el total del carrito"""
        self.total = sum(item.subtotal for item in self.items)
    
    def vaciar(self) -> None:
        """Vacía el carrito"""
        self.items = []
        self.total = 0.0
        self.updated_at = datetime.now().isoformat()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte el carrito a un diccionario para almacenar en Redis"""
        return {
            'id': self.id,
            'session_id': self.session_id,
            'items': [item.to_dict() for item in self.items],
            'total': self.total,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }
    
    def to_json(self) -> Dict[str, Any]:
        """Convierte el carrito a un diccionario JSON serializable"""
        return {
            'id': self.id,
            'sessionId': self.session_id,
            'items': [item.to_dict() for item in self.items],
            'total': self.total,
            'createdAt': self.created_at,
            'updatedAt': self.updated_at
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Carrito':
        """Crea un Carrito a partir de un diccionario"""
        carrito = cls(
            carrito_id=data.get('id'),
            session_id=data.get('session_id')
        )
        carrito.items = [ItemCarrito.from_dict(item) for item in data.get('items', [])]
        carrito.total = data.get('total', 0.0)
        carrito.created_at = data.get('created_at', datetime.now().isoformat())
        carrito.updated_at = data.get('updated_at', datetime.now().isoformat())
        return carrito
    
    @classmethod
    def from_json_str(cls, json_str: str) -> 'Carrito':
        """Crea un Carrito a partir de una cadena JSON"""
        data = json.loads(json_str)
        return cls.from_dict(data)
    
    def to_json_str(self) -> str:
        """Convierte el carrito a una cadena JSON"""
        return json.dumps(self.to_dict())
    
    def __repr__(self) -> str:
        return f"Carrito(id={self.id}, items={len(self.items)}, total={self.total})"
