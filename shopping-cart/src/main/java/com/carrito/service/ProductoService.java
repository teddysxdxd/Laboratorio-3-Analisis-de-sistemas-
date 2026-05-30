package com.carrito.service;

import com.carrito.model.Producto;
import com.carrito.repository.ProductoRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.List;

@Service
public class ProductoService {
    
    @Autowired
    private ProductoRepository productoRepository;
    
    public List<Producto> listarProductos() {
        return productoRepository.findAll();
    }
    
    public Producto obtenerProducto(Long id) {
        return productoRepository.findById(id).orElse(null);
    }
    
    public Producto crearProducto(Producto producto) {
        return productoRepository.save(producto);
    }
}