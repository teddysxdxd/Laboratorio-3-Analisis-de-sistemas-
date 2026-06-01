# Shopping Cart API (Python)

API de Carrito de Compras migrada a Python con:
- **Product Service**: MongoDB
- **Cart Service**: Redis
- **Framework**: Flask
- **Base de datos**: MongoDB + Redis
- **Contenedorización**: Docker

## 📋 Características

- ✅ Gestión de productos con MongoDB
- ✅ Carrito de compras con Redis (con expiración automática en 24h)
- ✅ Procesamiento de pedidos
- ✅ Validación de tarjetas de crédito (Algoritmo Luhn)
- ✅ API REST completa
- ✅ Integración con Docker Compose

## 🚀 Inicio Rápido

### Opción 1: Usando Docker Compose (Recomendado)

```bash
cd shopping-cart-python
docker-compose up -d
```

La aplicación estará disponible en: `http://localhost:8080`

### Opción 2: Instalación Local

**Requisitos:**
- Python 3.12+
- MongoDB 7.0+
- Redis 7.0+

**Instalación:**

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno
# En Windows:
venv\Scripts\activate
# En Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar aplicación
python run.py
```

## 📍 Endpoints Disponibles

### Productos

#### Listar todos los productos
```
GET /api/productos
```

#### Obtener producto por ID
```
GET /api/productos/{id}
```

#### Crear producto
```
POST /api/productos
Content-Type: application/json

{
  "nombre": "Laptop",
  "descripcion": "Laptop de alto rendimiento",
  "precio": 1200.00,
  "stock": 50
}
```

#### Actualizar producto
```
PUT /api/productos/{id}
Content-Type: application/json

{
  "nombre": "Laptop Pro",
  "descripcion": "Laptop de alto rendimiento",
  "precio": 1500.00,
  "stock": 45
}
```

#### Eliminar producto
```
DELETE /api/productos/{id}
```

### Carrito

#### Agregar producto al carrito
```
POST /api/carrito/agregar
Content-Type: application/json

{
  "carritoId": "opcional-id-del-carrito",
  "productoId": "id-del-producto",
  "cantidad": 2
}
```

Respuesta:
```json
{
  "id": "uuid-del-carrito",
  "sessionId": null,
  "items": [
    {
      "producto_id": "id-del-producto",
      "nombre": "Laptop",
      "precio": 1200.00,
      "cantidad": 2,
      "subtotal": 2400.00
    }
  ],
  "total": 2400.00,
  "createdAt": "2024-01-01T12:00:00",
  "updatedAt": "2024-01-01T12:05:00"
}
```

#### Obtener carrito
```
GET /api/carrito/{carritoId}
```

#### Vaciar carrito
```
DELETE /api/carrito/{carritoId}/vaciar
```

### Pedidos

#### Realizar pedido
```
POST /api/pedidos/realizar
Content-Type: application/json

{
  "carritoId": "id-del-carrito",
  "numeroTarjeta": "4532015112830366"
}
```

Respuesta:
```json
{
  "id": "id-del-pedido",
  "carritoId": "id-del-carrito",
  "numeroTarjeta": "****0366",
  "montoTotal": 2400.00,
  "estado": "PROCESADO",
  "detalles": [
    {
      "producto_id": "id-del-producto",
      "nombre": "Laptop",
      "cantidad": 2,
      "precio_unitario": 1200.00,
      "subtotal": 2400.00
    }
  ],
  "fechaCreacion": "2024-01-01T12:00:00",
  "fechaPago": "2024-01-01T12:06:00"
}
```

#### Obtener pedido
```
GET /api/pedidos/{pedidoId}
```

## 🏗️ Estructura del Proyecto

```
shopping-cart-python/
├── app/
│   ├── config/
│   │   └── __init__.py          # Configuración
│   ├── models/
│   │   ├── __init__.py
│   │   ├── producto.py          # Modelo de Producto
│   │   ├── carrito.py           # Modelos de Carrito e ItemCarrito
│   │   └── pedido.py            # Modelos de Pedido
│   ├── services/
│   │   └── __init__.py          # Servicios y Repositorios
│   ├── routes/
│   │   └── __init__.py          # Rutas/Endpoints
│   └── __init__.py              # Factory de aplicación
├── run.py                        # Punto de entrada
├── requirements.txt              # Dependencias
├── Dockerfile                    # Configuración Docker
├── docker-compose.yml            # Orquestación de contenedores
├── .env                          # Variables de entorno
├── .gitignore                    # Archivos a ignorar en git
└── README.md                     # Este archivo
```

## 🗄️ Bases de Datos

### MongoDB
- **Host**: localhost:27017
- **Base de datos**: shopping_cart
- **Colecciones**:
  - `productos`: Almacena todos los productos
  - `pedidos`: Almacena los pedidos realizados

### Redis
- **Host**: localhost:6379
- **Propósito**: Almacenamiento de carritos con expiración automática en 24 horas
- **Estructura clave**: `carrito:{id}`

## 🔒 Seguridad

- **Validación de tarjetas**: Se implementó el algoritmo de Luhn para validar números de tarjeta
- **Números de tarjeta ocultos**: Se almacenan solo los últimos 4 dígitos en pedidos
- **Validación de entrada**: Se valida cada entrada del usuario
- **Manejo de errores**: Respuestas de error claras sin exponer detalles internos

## 📝 Testing

### Ejemplo de flujo completo:

```bash
# 1. Crear un producto
curl -X POST http://localhost:8080/api/productos \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Mouse",
    "descripcion": "Mouse inalámbrico",
    "precio": 25.00,
    "stock": 100
  }'

# 2. Agregar al carrito (copiar el ID del producto)
curl -X POST http://localhost:8080/api/carrito/agregar \
  -H "Content-Type: application/json" \
  -d '{
    "productoId": "<PRODUCT_ID>",
    "cantidad": 2
  }'

# 3. Ver carrito (copiar el carritoId de la respuesta anterior)
curl http://localhost:8080/api/carrito/<CARRITO_ID>

# 4. Realizar pedido
curl -X POST http://localhost:8080/api/pedidos/realizar \
  -H "Content-Type: application/json" \
  -d '{
    "carritoId": "<CARRITO_ID>",
    "numeroTarjeta": "4532015112830366"
  }'
```

## 🐳 Comandos Docker

```bash
# Iniciar contenedores
docker-compose up -d

# Ver logs
docker-compose logs -f app

# Detener contenedores
docker-compose down

# Eliminar volúmenes
docker-compose down -v
```

## 📦 Cambios en la Migración

### De Java a Python:

| Aspecto | Java | Python |
|--------|------|--------|
| Framework | Spring Boot | Flask |
| BD Productos | MySQL | MongoDB |
| BD Carrito | MySQL (JPA) | Redis |
| Lenguaje | Java 17 | Python 3.12 |
| Contenedor | Docker + Gradle | Docker + pip |

## 🤝 Contribuciones

Este proyecto fue migrado de Java a Python manteniendo la misma funcionalidad.

## 📄 Licencia

MIT License
