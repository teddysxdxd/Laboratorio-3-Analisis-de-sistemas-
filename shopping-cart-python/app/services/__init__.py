"""
Servicios de Producto y Carrito
"""
from pymongo import MongoClient
import redis
import json


class ProductoRepository:
    """
    Repositorio para gestionar productos en MongoDB.
    """
    
    def __init__(self, db, db_name: str = "shopping_cart"):
        # Cambiar: recibir db directamente en lugar de mongo_client
        # Si recibes mongo_client, extrae la db
        if isinstance(db, MongoClient):
            self.db = db[db_name]
        else:
            self.db = db
        self.collection = self.db["productos"]
        # ❌ ELIMINA ESTA LÍNEA - MongoDB ya tiene índice único en _id
        # self.collection.create_index("_id", unique=True)
        
        # ✅ Solo crea otros índices si son necesarios
        self.collection.create_index("nombre")  # Este sí es útil
    
    def crear_indice(self):
        """Crea índices en la colección"""
        self.collection.create_index("nombre")
    
    def listar_todos(self) -> list:
        """Obtiene todos los productos"""
        from app.models.producto import Producto
        productos = []
        for doc in self.collection.find():
            productos.append(Producto.from_dict(doc))
        return productos
    
    def obtener_por_id(self, producto_id: str):
        """Obtiene un producto por su ID"""
        from app.models.producto import Producto
        from bson import ObjectId
        
        try:
            doc = self.collection.find_one({"_id": ObjectId(producto_id)})
            if doc:
                return Producto.from_dict(doc)
        except:
            pass
        return None
    
    def crear(self, producto) -> str:
        """Crea un nuevo producto"""
        from bson import ObjectId
        producto_dict = producto.to_dict()
        result = self.collection.insert_one(producto_dict)
        return str(result.inserted_id)
    
    def actualizar(self, producto_id: str, producto) -> bool:
        """Actualiza un producto"""
        from bson import ObjectId
        resultado = self.collection.update_one(
            {"_id": ObjectId(producto_id)},
            {"$set": {
                "nombre": producto.nombre,
                "descripcion": producto.descripcion,
                "precio": producto.precio,
                "stock": producto.stock
            }}
        )
        return resultado.modified_count > 0
    
    def eliminar(self, producto_id: str) -> bool:
        """Elimina un producto"""
        from bson import ObjectId
        resultado = self.collection.delete_one({"_id": ObjectId(producto_id)})
        return resultado.deleted_count > 0
    
    def actualizar_stock(self, producto_id: str, cantidad: int) -> bool:
        """Actualiza el stock de un producto"""
        from bson import ObjectId
        resultado = self.collection.update_one(
            {"_id": ObjectId(producto_id)},
            {"$inc": {"stock": -cantidad}}
        )
        return resultado.modified_count > 0


class CarritoRepository:
    """
    Repositorio para gestionar carritos en Redis.
    """
    
    def __init__(self, redis_client: redis.Redis):
        self.redis = redis_client
        self.prefix = "carrito:"
    
    def obtener(self, carrito_id: str):
        """Obtiene un carrito por su ID"""
        from app.models.carrito import Carrito
        
        carrito_data = self.redis.get(f"{self.prefix}{carrito_id}")
        if carrito_data:
            return Carrito.from_json_str(carrito_data.decode('utf-8'))
        return None
    
    def guardar(self, carrito) -> str:
        """Guarda un carrito"""
        carrito_json = carrito.to_json_str()
        self.redis.setex(
            f"{self.prefix}{carrito.id}",
            86400,  # 24 horas de expiración
            carrito_json
        )
        return carrito.id
    
    def eliminar(self, carrito_id: str) -> bool:
        """Elimina un carrito"""
        resultado = self.redis.delete(f"{self.prefix}{carrito_id}")
        return resultado > 0
    
    def existe(self, carrito_id: str) -> bool:
        """Verifica si un carrito existe"""
        return self.redis.exists(f"{self.prefix}{carrito_id}") > 0


class ProductoService:
    """
    Servicio de lógica de negocio para productos.
    """
    
    def __init__(self, producto_repo: ProductoRepository):
        self.repo = producto_repo
    
    def listar_productos(self) -> list:
        """Lista todos los productos"""
        return self.repo.listar_todos()
    
    def obtener_producto(self, producto_id: str):
        """Obtiene un producto específico"""
        return self.repo.obtener_por_id(producto_id)
    
    def crear_producto(self, nombre: str, descripcion: str, 
                      precio: float, stock: int):
        """Crea un nuevo producto"""
        from app.models.producto import Producto
        
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a 0")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo")
        
        producto = Producto(nombre, descripcion, precio, stock)
        producto_id = self.repo.crear(producto)
        return self.repo.obtener_por_id(producto_id)
    
    def actualizar_producto(self, producto_id: str, nombre: str = None, 
                          descripcion: str = None, precio: float = None, 
                          stock: int = None) -> bool:
        """Actualiza un producto"""
        producto = self.repo.obtener_por_id(producto_id)
        if not producto:
            raise ValueError(f"Producto {producto_id} no encontrado")
        
        if nombre:
            producto.nombre = nombre
        if descripcion:
            producto.descripcion = descripcion
        if precio is not None:
            if precio <= 0:
                raise ValueError("El precio debe ser mayor a 0")
            producto.precio = precio
        if stock is not None:
            if stock < 0:
                raise ValueError("El stock no puede ser negativo")
            producto.stock = stock
        
        return self.repo.actualizar(producto_id, producto)
    
    def eliminar_producto(self, producto_id: str) -> bool:
        """Elimina un producto"""
        return self.repo.eliminar(producto_id)


class CarritoService:
    """
    Servicio de lógica de negocio para carritos.
    """
    
    def __init__(self, carrito_repo: CarritoRepository, 
                 producto_repo: ProductoRepository):
        self.carrito_repo = carrito_repo
        self.producto_repo = producto_repo
    
    def obtener_o_crear_carrito(self, carrito_id: str = None):
        """Obtiene un carrito existente o crea uno nuevo"""
        from app.models.carrito import Carrito
        
        if carrito_id:
            carrito = self.carrito_repo.obtener(carrito_id)
            if carrito:
                return carrito
        
        # Crear nuevo carrito
        carrito = Carrito()
        self.carrito_repo.guardar(carrito)
        return carrito
    
    def agregar_producto(self, carrito_id: str, producto_id: str, 
                        cantidad: int):
        """Agrega un producto al carrito"""
        from app.models.carrito import Carrito, ItemCarrito
        
        # Validar cantidad
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a 0")
        
        # Obtener o crear carrito
        carrito = self.obtener_o_crear_carrito(carrito_id)
        
        # Obtener producto
        producto = self.producto_repo.obtener_por_id(producto_id)
        if not producto:
            raise ValueError(f"Producto {producto_id} no encontrado")
        
        # Validar stock
        if producto.stock < cantidad:
            raise ValueError(f"Stock insuficiente. Disponibles: {producto.stock}")
        
        # Crear item y agregar al carrito
        item = ItemCarrito(
            producto_id=producto.id,
            nombre=producto.nombre,
            precio=producto.precio,
            cantidad=cantidad,
            subtotal=producto.precio * cantidad
        )
        carrito.agregar_item(item)
        
        # Guardar carrito
        self.carrito_repo.guardar(carrito)
        
        return carrito
    
    def obtener_carrito(self, carrito_id: str):
        """Obtiene un carrito"""
        return self.carrito_repo.obtener(carrito_id)
    
    def vaciar_carrito(self, carrito_id: str) -> bool:
        """Vacía un carrito"""
        carrito = self.carrito_repo.obtener(carrito_id)
        if carrito:
            carrito.vaciar()
            self.carrito_repo.guardar(carrito)
            return True
        return False
    
    def eliminar_carrito(self, carrito_id: str) -> bool:
        """Elimina un carrito"""
        return self.carrito_repo.eliminar(carrito_id)


class PedidoRepository:
    """
    Repositorio para gestionar pedidos en MongoDB.
    """
    
    def __init__(self, db, db_name: str = "shopping_cart"):
        # Cambiar: recibir db directamente
        if isinstance(db, MongoClient):
            self.db = db[db_name]
        else:
            self.db = db
        self.collection = self.db["pedidos"]
        # ❌ ELIMINA ESTA LÍNEA
        # self.collection.create_index("_id", unique=True)
    
    def crear(self, pedido):
        """Crea un nuevo pedido"""
        from bson import ObjectId
        pedido_dict = pedido.to_dict()
        result = self.collection.insert_one(pedido_dict)
        return str(result.inserted_id)
    
    def obtener_por_id(self, pedido_id: str):
        """Obtiene un pedido por su ID"""
        from app.models.pedido import Pedido
        from bson import ObjectId
        
        try:
            doc = self.collection.find_one({"_id": ObjectId(pedido_id)})
            if doc:
                return Pedido.from_dict(doc)
        except:
            pass
        return None
    
    def actualizar_estado(self, pedido_id: str, nuevo_estado: str) -> bool:
        """Actualiza el estado de un pedido"""
        from bson import ObjectId
        from datetime import datetime
        
        resultado = self.collection.update_one(
            {"_id": ObjectId(pedido_id)},
            {"$set": {
                "estado": nuevo_estado,
                "fecha_pago": datetime.now().isoformat() if nuevo_estado == "PROCESADO" else None
            }}
        )
        return resultado.modified_count > 0
    
    def listar_por_carrito(self, carrito_id: str) -> list:
        """Lista todos los pedidos de un carrito"""
        from app.models.pedido import Pedido
        
        pedidos = []
        for doc in self.collection.find({"carrito_id": carrito_id}):
            pedidos.append(Pedido.from_dict(doc))
        return pedidos


class PedidoService:
    """
    Servicio de lógica de negocio para pedidos.
    """
    
    def __init__(self, pedido_repo: PedidoRepository, 
                 carrito_repo: CarritoRepository,
                 producto_repo: ProductoRepository):
        self.pedido_repo = pedido_repo
        self.carrito_repo = carrito_repo
        self.producto_repo = producto_repo
    
    def realizar_pedido(self, carrito_id: str, numero_tarjeta: str):
        """Realiza un pedido basado en un carrito"""
        from app.models.pedido import Pedido, DetallePedido
        
        # Obtener carrito
        carrito = self.carrito_repo.obtener(carrito_id)
        if not carrito:
            raise ValueError(f"Carrito {carrito_id} no encontrado")
        
        if not carrito.items:
            raise ValueError("El carrito está vacío")
        
        # Validar tarjeta (formato básico)
        if not self._validar_tarjeta(numero_tarjeta):
            raise ValueError("Número de tarjeta inválido")
        
        # Crear pedido
        pedido = Pedido(
            carrito_id=carrito_id,
            monto_total=carrito.total,
            numero_tarjeta=numero_tarjeta
        )
        
        # Agregar detalles
        for item in carrito.items:
            detalle = DetallePedido(
                producto_id=item.producto_id,
                nombre=item.nombre,
                cantidad=item.cantidad,
                precio_unitario=item.precio,
                subtotal=item.subtotal
            )
            pedido.agregar_detalle(detalle)
            
            # Actualizar stock del producto
            self.producto_repo.actualizar_stock(item.producto_id, item.cantidad)
        
        # Procesar pago y guardar pedido
        if self._procesar_pago(numero_tarjeta, carrito.total):
            pedido.marcar_procesado()
            pedido_id = self.pedido_repo.crear(pedido)
            
            # Limpiar carrito
            self.carrito_repo.eliminar(carrito_id)
            
            return self.pedido_repo.obtener_por_id(pedido_id)
        else:
            raise ValueError("Error al procesar el pago")
    
    def obtener_pedido(self, pedido_id: str):
        """Obtiene un pedido"""
        return self.pedido_repo.obtener_por_id(pedido_id)
    
    @staticmethod
    def _validar_tarjeta(numero_tarjeta: str) -> bool:
        """Valida el formato de la tarjeta"""
        # Remover espacios
        numero_tarjeta = numero_tarjeta.replace(" ", "")
        
        # Debe ser numérico y tener 13-19 dígitos
        if not numero_tarjeta.isdigit():
            return False
        if not (13 <= len(numero_tarjeta) <= 19):
            return False
        
        # Algoritmo de Luhn (opcional, pero recomendado)
        return PedidoService._algoritmo_luhn(numero_tarjeta)
    
    @staticmethod
    def _algoritmo_luhn(numero_tarjeta: str) -> bool:
        """Valida usando el algoritmo de Luhn"""
        def digitos_de(n):
            return [int(d) for d in str(n)]
        
        digitos = digitos_de(numero_tarjeta)
        pares = digitos[-2::-2]
        pares = [2 * x for x in pares]
        pares = [x - 9 if x > 9 else x for x in pares]
        suma = sum(pares) + sum(digitos[-1::-2])
        return suma % 10 == 0
    
    @staticmethod
    def _procesar_pago(numero_tarjeta: str, monto: float) -> bool:
        """Simula el procesamiento del pago"""
        # En una aplicación real, aquí se llamaría a un gateway de pago
        import time
        
        # Simular procesamiento
        print(f"Procesando pago de ${monto} con tarjeta {numero_tarjeta[-4:]}...")
        time.sleep(0.5)
        
        # Simular éxito (90% de probabilidad)
        import random
        return random.random() < 0.9