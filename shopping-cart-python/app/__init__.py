from flask import Flask
from flask_cors import CORS
from app.config import Config
from app.routes import crear_blueprints
import redis
from pymongo import MongoClient

def create_app(config=None):
    app = Flask(__name__)
    CORS(app)
    
    if config:
        app.config.from_object(config)
    
    # Conectar a MongoDB
    mongo_user = app.config.get('MONGO_USER', 'root')
    mongo_password = app.config.get('MONGO_PASSWORD', 'example')
    mongo_host = app.config.get('MONGO_HOST', 'mongodb_carrito')
    mongo_port = app.config.get('MONGO_PORT', 27017)
    mongo_db_name = app.config.get('MONGO_DB', 'shopping_cart')
    
    mongo_uri = f"mongodb://{mongo_user}:{mongo_password}@{mongo_host}:{mongo_port}/"
    mongo_client = MongoClient(mongo_uri)
    mongo_db = mongo_client[mongo_db_name]
    
    # Probar conexión
    try:
        mongo_client.admin.command('ping')
        print("✓ Conexión a MongoDB establecida")
    except Exception as e:
        print(f"✗ Error conectando a MongoDB: {e}")
        raise
    
    # Conectar a Redis
    redis_client = redis.Redis(
        host=app.config.get('REDIS_HOST', 'redis_carrito'),
        port=app.config.get('REDIS_PORT', 6379),
        password=app.config.get('REDIS_PASSWORD', None),
        decode_responses=True
    )
    
    try:
        redis_client.ping()
        print("✓ Conexión a Redis establecida")
    except Exception as e:
        print(f"✗ Error conectando a Redis: {e}")
        raise
    
    # Crear blueprints
    blueprints = crear_blueprints(mongo_db, redis_client)
    
    for blueprint in blueprints:
        app.register_blueprint(blueprint)
    
    return app
