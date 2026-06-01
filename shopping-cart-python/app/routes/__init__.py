from flask import Blueprint
from app.services import (
    ProductoRepository, 
    CarritoRepository, 
    ProductoService,
    CarritoService,
    PedidoRepository,
    PedidoService
)

def crear_blueprints(mongo_db, redis_client):
    """Crea y configura los blueprints de la aplicación"""
    
    # Repositorios - Pasar la base de datos directamente
    producto_repo = ProductoRepository(mongo_db)  # ← Pasar db, no client
    carrito_repo = CarritoRepository(redis_client)
    pedido_repo = PedidoRepository(mongo_db)  # ← Pasar db, no client
    
    # Servicios
    producto_service = ProductoService(producto_repo)
    carrito_service = CarritoService(carrito_repo, producto_repo)
    pedido_service = PedidoService(pedido_repo, carrito_repo, producto_repo)
    
    # Blueprints
    from app.routes.productos import productos_bp
    from app.routes.carrito import carrito_bp
    from app.routes.pedidos import pedidos_bp
    
    # Inyectar dependencias
    productos_bp.producto_service = producto_service
    carrito_bp.carrito_service = carrito_service
    pedidos_bp.pedido_service = pedido_service
    
    return [productos_bp, carrito_bp, pedidos_bp]