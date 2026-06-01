"""
Modelos de Pedido - Almacenados en MongoDB
"""
from typing import Optional, Dict, Any, List
from datetime import datetime
from bson import ObjectId


class DetallePedido:
    """
    Representa un detalle de un pedido.
    """
    
    def __init__(self, producto_id: str, nombre: str, cantidad: int, 
                 precio_unitario: float, subtotal: float):
        self.producto_id = producto_id
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario
        self.subtotal = subtotal
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte el detalle a un diccionario"""
        return {
            'producto_id': self.producto_id,
            'nombre': self.nombre,
            'cantidad': self.cantidad,
            'precio_unitario': self.precio_unitario,
            'subtotal': self.subtotal
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'DetallePedido':
        """Crea un DetallePedido a partir de un diccionario"""
        return cls(
            producto_id=data.get('producto_id'),
            nombre=data.get('nombre'),
            cantidad=data.get('cantidad'),
            precio_unitario=data.get('precio_unitario'),
            subtotal=data.get('subtotal')
        )


class Pedido:
    """
    Representa un Pedido en el sistema.
    Se almacena en MongoDB.
    """
    
    def __init__(self, carrito_id: str, monto_total: float, 
                 numero_tarjeta: str, estado: str = "PENDIENTE",
                 id: Optional[str] = None):
        self.id = str(id) if id else str(ObjectId())
        self.carrito_id = carrito_id
        self.numero_tarjeta = numero_tarjeta
        self.monto_total = monto_total
        self.estado = estado  # PENDIENTE, PROCESADO, COMPLETADO, CANCELADO
        self.detalles: List[DetallePedido] = []
        self.fecha_creacion = datetime.now().isoformat()
        self.fecha_pago = None
    
    def agregar_detalle(self, detalle: DetallePedido) -> None:
        """Agrega un detalle al pedido"""
        self.detalles.append(detalle)
    
    def marcar_procesado(self) -> None:
        """Marca el pedido como procesado"""
        self.estado = "PROCESADO"
        self.fecha_pago = datetime.now().isoformat()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convierte el pedido a un diccionario para almacenar en MongoDB"""
        return {
            '_id': ObjectId(self.id) if isinstance(self.id, str) else self.id,
            'carrito_id': self.carrito_id,
            'numero_tarjeta': self._ocultar_tarjeta(self.numero_tarjeta),
            'monto_total': self.monto_total,
            'estado': self.estado,
            'detalles': [d.to_dict() for d in self.detalles],
            'fecha_creacion': self.fecha_creacion,
            'fecha_pago': self.fecha_pago
        }
    
    def to_json(self) -> Dict[str, Any]:
        """Convierte el pedido a un diccionario JSON serializable"""
        return {
            'id': self.id,
            'carritoId': self.carrito_id,
            'numeroTarjeta': self._ocultar_tarjeta(self.numero_tarjeta),
            'montoTotal': self.monto_total,
            'estado': self.estado,
            'detalles': [d.to_dict() for d in self.detalles],
            'fechaCreacion': self.fecha_creacion,
            'fechaPago': self.fecha_pago
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Pedido':
        """Crea un Pedido a partir de un diccionario de MongoDB"""
        id_value = str(data.get('_id')) if '_id' in data else data.get('id')
        pedido = cls(
            carrito_id=data.get('carrito_id'),
            monto_total=data.get('monto_total'),
            numero_tarjeta=data.get('numero_tarjeta'),
            estado=data.get('estado', 'PENDIENTE'),
            id=id_value
        )
        pedido.detalles = [DetallePedido.from_dict(d) for d in data.get('detalles', [])]
        pedido.fecha_creacion = data.get('fecha_creacion')
        pedido.fecha_pago = data.get('fecha_pago')
        return pedido
    
    @staticmethod
    def _ocultar_tarjeta(numero_tarjeta: str) -> str:
        """Oculta el número de tarjeta para seguridad"""
        if len(numero_tarjeta) >= 4:
            return '*' * (len(numero_tarjeta) - 4) + numero_tarjeta[-4:]
        return numero_tarjeta
    
    def __repr__(self) -> str:
        return f"Pedido(id={self.id}, monto={self.monto_total}, estado={self.estado})"
