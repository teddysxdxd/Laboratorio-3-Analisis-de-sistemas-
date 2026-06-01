# 🚀 GUÍA RÁPIDA DE INICIO

## 1️⃣ Iniciar con Docker (Lo Más Fácil)

```bash
cd shopping-cart-python
docker-compose up -d
```

✅ Espera 30 segundos para que levante todo
✅ API disponible en: http://localhost:8080

---

## 2️⃣ Verificar que está funcionando

```bash
curl http://localhost:8080/health
```

Deberías ver:
```json
{
  "status": "healthy",
  "service": "Shopping Cart API (Python)",
  "version": "1.0.0"
}
```

---

## 3️⃣ Cargar Datos de Prueba

```bash
# Opción A: Dentro del contenedor
docker-compose exec app python init-data.py

# Opción B: Localmente (si tienes MongoDB corriendo)
python init-data.py
```

---

## 4️⃣ Probar Endpoints

### Listar Productos
```bash
curl http://localhost:8080/api/productos
```

### Crear Producto
```bash
curl -X POST http://localhost:8080/api/productos \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Notebook",
    "descripcion": "Notebook gamer",
    "precio": 1500,
    "stock": 10
  }'
```

### Agregar al Carrito
```bash
# Reemplaza PRODUCT_ID con el ID del producto anterior
curl -X POST http://localhost:8080/api/carrito/agregar \
  -H "Content-Type: application/json" \
  -d '{
    "productoId": "PRODUCT_ID",
    "cantidad": 2
  }'
```

Respuesta (guardar CARRITO_ID):
```json
{
  "id": "CARRITO_ID",
  ...
}
```

### Realizar Pedido
```bash
# Reemplaza CARRITO_ID
curl -X POST http://localhost:8080/api/pedidos/realizar \
  -H "Content-Type: application/json" \
  -d '{
    "carritoId": "CARRITO_ID",
    "numeroTarjeta": "4532015112830366"
  }'
```

---

## 5️⃣ Usar Postman (Más Fácil)

1. Abre **Postman**
2. Click en **Import**
3. Elige el archivo: `shopping-cart-api.postman_collection.json`
4. ¡Listo! Todos los endpoints están configurados

---

## 📊 Comandos Docker Útiles

```bash
# Ver logs
docker-compose logs -f app

# Detener todo
docker-compose down

# Eliminar datos
docker-compose down -v

# Reiniciar
docker-compose restart app

# Conectar a MongoDB
docker-compose exec mongodb mongosh

# Conectar a Redis
docker-compose exec redis redis-cli
```

---

## 💾 Ubicación de Datos

- **Productos**: MongoDB - Base de datos `shopping_cart`, colección `productos`
- **Carritos**: Redis - Claves como `carrito:{uuid}`
- **Pedidos**: MongoDB - Base de datos `shopping_cart`, colección `pedidos`

---

## 🔍 Ver Estado de Servicios

```bash
docker-compose ps
```

Deberías ver 3 contenedores:
- ✅ mongodb_carrito (running)
- ✅ redis_carrito (running)
- ✅ python_carrito_app (running)

---

## ⚠️ Troubleshooting

### ❌ "Cannot connect to Docker daemon"
→ Asegúrate que Docker Desktop está corriendo

### ❌ Puerto 8080 ya está en uso
→ Cambia en `docker-compose.yml`: `"8081:8080"` en lugar de `"8080:8080"`

### ❌ Error de conexión a MongoDB/Redis
→ Ejecuta: `docker-compose restart`

### ❌ Quiero desarrollo local (sin Docker)

```bash
# Instalar Python 3.12+
# Instalar MongoDB 7.0+
# Instalar Redis 7.0+

# En la carpeta del proyecto
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

---

## 📍 URLs Importantes

| Componente | URL |
|-----------|-----|
| API | http://localhost:8080 |
| Health Check | http://localhost:8080/health |
| MongoDB | mongodb://localhost:27017 |
| Redis | redis://localhost:6379 |
| Mongo Express (si lo necesitas) | http://localhost:8081 |

---

## 🎯 Ejemplo Completo (Copy & Paste)

```bash
# 1. Iniciar
cd shopping-cart-python
docker-compose up -d

# 2. Esperar 30 segundos
sleep 30

# 3. Verificar
curl http://localhost:8080/health

# 4. Cargar datos
docker-compose exec app python init-data.py

# 5. Listar productos
curl http://localhost:8080/api/productos
```

---

## ✅ Está funcionando cuando ves:

```bash
$ curl http://localhost:8080/health
{
  "status": "healthy",
  "service": "Shopping Cart API (Python)",
  "version": "1.0.0"
}
```

---

**¡Listo! Tu API está corriendo. Ahora ve a `shopping-cart-python` y abre `README.md` para más detalles.** 🎉
