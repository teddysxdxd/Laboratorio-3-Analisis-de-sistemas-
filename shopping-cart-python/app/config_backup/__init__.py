from typing import List, Optional
from bson import ObjectId
from app.models.producto import Producto

class ProductoRepository:
    def __init__(self, db):  # ⚠️ Recibir db, no client
        self.collection = db['productos']
        # ❌ ELIMINA esta línea:
        # self.collection.create_index("_id", unique=True)
        
        # ✅ Opcional: crear índices útiles (no en _id)
        # self.collection.create_index("nombre")
        # self.collection.create_index("precio")
    
    def crear(self, producto: Producto) -> str:
        """Crea un nuevo producto"""
        producto_dict = producto.to_dict()
        result = self.collection.insert_one(producto_dict)
        return str(result.inserted_id)
    
    def obtener_por_id(self, producto_id: str) -> Optional[Producto]:
        """Obtiene un producto por su ID"""
        try:
            obj_id = ObjectId(producto_id)
            data = self.collection.find_one({"_id": obj_id})
            if data:
                return Producto.from_dict(data)
            return None
        except:
            return None
    
    def obtener_todos(self) -> List[Producto]:
        """Obtiene todos los productos"""
        productos = []
        for data in self.collection.find():
            productos.append(Producto.from_dict(data))
        return productos
    
    def actualizar_stock(self, producto_id: str, cantidad: int) -> bool:
        """Actualiza el stock de un producto"""
        try:
            obj_id = ObjectId(producto_id)
            result = self.collection.update_one(
                {"_id": obj_id},
                {"$inc": {"stock": -cantidad}}
            )
            return result.modified_count > 0
        except:
            return False