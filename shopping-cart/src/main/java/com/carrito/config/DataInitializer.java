package com.carrito.config;

import com.carrito.model.Producto;
import com.carrito.repository.ProductoRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.CommandLineRunner;
import org.springframework.stereotype.Component;

@Component
public class DataInitializer implements CommandLineRunner {
    
    @Autowired
    private ProductoRepository productoRepository;
    
    @Override
    public void run(String... args) throws Exception {
        if (productoRepository.count() == 0) {
            productoRepository.save(new Producto(null, "Laptop Gaming", "Laptop de alta gama", 1200.00, 10));
            productoRepository.save(new Producto(null, "Mouse Inalámbrico", "Mouse ergonómico", 35.00, 50));
            productoRepository.save(new Producto(null, "Teclado Mecánico", "Teclado RGB", 85.00, 30));
            productoRepository.save(new Producto(null, "Monitor 24\"", "Monitor Full HD", 250.00, 15));
            productoRepository.save(new Producto(null, "Audífonos Bluetooth", "Audífonos con cancelación", 75.00, 40));
            System.out.println("Datos de productos cargados exitosamente");
        }
    }
}