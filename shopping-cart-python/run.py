"""
Punto de entrada de la aplicación
"""
import os
from app import create_app
from app.config import get_config


if __name__ == '__main__':
    # Obtener configuración
    env = os.getenv('FLASK_ENV', 'development')
    config = get_config(env)
    
    # Crear aplicación
    app = create_app(config)
    
    # Ejecutar
    app.run(
        host=os.getenv('FLASK_HOST', '0.0.0.0'),
        port=int(os.getenv('FLASK_PORT', 8080)),
        debug=config.DEBUG
    )
