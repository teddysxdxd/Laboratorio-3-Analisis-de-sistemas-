import os

class Config:
    # MongoDB
    MONGO_HOST = os.getenv('MONGO_HOST', 'mongodb_carrito')
    MONGO_PORT = int(os.getenv('MONGO_PORT', 27017))
    MONGO_USER = os.getenv('MONGO_USER', 'root')
    MONGO_PASSWORD = os.getenv('MONGO_PASSWORD', 'example')
    MONGO_DB = os.getenv('MONGO_DB', 'shopping_cart')
    
    # Redis
    REDIS_HOST = os.getenv('REDIS_HOST', 'redis_carrito')
    REDIS_PORT = int(os.getenv('REDIS_PORT', 6379))
    REDIS_PASSWORD = os.getenv('REDIS_PASSWORD', None)
    
    # Flask
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = os.getenv('DEBUG', True)
