#!/usr/bin/env python
import os
import sys
from pymongo import MongoClient
from app.models.producto import Producto
from app.services import ProductoRepository

def main():
    print("=== Inicializador de Datos ===")
    
    try:
        # Configuración
        mongo_host = os.getenv('MONGO_HOST', 'mongodb_carrito')
        mongo_port = os.getenv('MONGO_PORT', '27017')
        mongo_user = os.getenv('MONGO_USER', 'root')
        mongo_password = os.getenv('MONGO_PASSWORD', 'example')
        mongo_db_name = os.getenv('MONGO_DB', 'shopping_cart')
        
        # Conectar
        mongo_uri = f"mongodb://{mongo_user}:{mongo_password}@{mongo_host}:{mongo_port}/"
        print(f"Conectando a MongoDB...")
        
        client = MongoClient(mongo_uri)
        client.admin.command('ping')
        print("✓ Conectado a MongoDB")
        
        db = client[mongo_db_name]
        repo = ProductoRepository(db)
        
        # Datos de prueba
        productos_data = [
            {"nombre": "Laptop", "descripcion": "Laptop de alto rendimiento", "precio": 1200.00, "stock": 50},
            {"nombre": "Mouse", "descripcion": "Mouse inalámbrico", "precio": 25.00, "stock": 100},
            {"nombre": "Teclado", "descripcion": "Teclado mecánico RGB", "precio": 120.00, "stock": 75},
            {"nombre": "Monitor", "descripcion": "Monitor 27 pulgadas", "precio": 350.00, "stock": 30},
        ]
        
        # Limpiar e insertar
        db['productos'].delete_many({})
        print("✓ Colección limpiada")
        
        for prod_data in productos_data:
            producto = Producto(**prod_data)
            producto_id = repo.crear(producto)
            print(f"✓ Producto creado: {prod_data['nombre']} (ID: {producto_id})")
        
        print("\n✓ Inicialización completada")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()
