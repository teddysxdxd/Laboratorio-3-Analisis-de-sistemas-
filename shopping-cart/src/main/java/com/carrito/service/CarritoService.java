package com.carrito.service;

import com.carrito.model.Carrito;
import com.carrito.model.ItemCarrito;
import com.carrito.model.Producto;
import com.carrito.repository.CarritoRepository;
import com.carrito.repository.ItemCarritoRepository;
import com.carrito.repository.ProductoRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class CarritoService {
    
    @Autowired
    private CarritoRepository carritoRepository;
    
    @Autowired
    private ItemCarritoRepository itemCarritoRepository;
    
    @Autowired
    private ProductoRepository productoRepository;
    
    public Carrito obtenerOCrearCarrito(Long carritoId) {
        if (carritoId != null) {
            return carritoRepository.findById(carritoId).orElse(new Carrito());
        }
        Carrito nuevoCarrito = new Carrito();
        return carritoRepository.save(nuevoCarrito);
    }
    
    @Transactional
    public Carrito agregarProducto(Long carritoId, Long productoId, Integer cantidad) {
        Carrito carrito = obtenerOCrearCarrito(carritoId);
        Producto producto = productoRepository.findById(productoId)
            .orElseThrow(() -> new RuntimeException("Producto no encontrado"));
        
        if (producto.getStock() < cantidad) {
            throw new RuntimeException("Stock insuficiente");
        }
        
        // Verificar si el producto ya está en el carrito
        ItemCarrito itemExistente = carrito.getItems().stream()
            .filter(item -> item.getProducto().getId().equals(productoId))
            .findFirst()
            .orElse(null);
        
        if (itemExistente != null) {
            itemExistente.setCantidad(itemExistente.getCantidad() + cantidad);
            itemExistente.setSubtotal(itemExistente.getCantidad() * producto.getPrecio());
        } else {
            ItemCarrito nuevoItem = new ItemCarrito();
            nuevoItem.setCarrito(carrito);
            nuevoItem.setProducto(producto);
            nuevoItem.setCantidad(cantidad);
            nuevoItem.setSubtotal(producto.getPrecio() * cantidad);
            carrito.getItems().add(nuevoItem);
        }
        
        // Actualizar total del carrito
        double total = carrito.getItems().stream()
            .mapToDouble(ItemCarrito::getSubtotal)
            .sum();
        carrito.setTotal(total);
        
        return carritoRepository.save(carrito);
    }
    
    public Carrito obtenerCarrito(Long carritoId) {
        return carritoRepository.findById(carritoId).orElse(null);
    }
    
    @Transactional
    public void vaciarCarrito(Long carritoId) {
        Carrito carrito = carritoRepository.findById(carritoId).orElse(null);
        if (carrito != null) {
            itemCarritoRepository.deleteAll(carrito.getItems());
            carrito.getItems().clear();
            carrito.setTotal(0.0);
            carritoRepository.save(carrito);
        }
    }
}