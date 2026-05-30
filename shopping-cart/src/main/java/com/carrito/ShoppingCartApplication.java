package com.carrito;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class ShoppingCartApplication {
    public static void main(String[] args) {
        SpringApplication.run(ShoppingCartApplication.class, args);
        System.out.println("=== CARRITO DE COMPRAS API ===");
        System.out.println("Aplicación iniciada correctamente");
        System.out.println("Endpoints disponibles:");
        System.out.println("  GET  /api/productos     - Listar productos");
        System.out.println("  POST /api/carrito/agregar - Agregar al carrito");
        System.out.println("  GET  /api/carrito/{id}  - Ver carrito");
        System.out.println("  POST /api/pedidos/realizar - Realizar pedido con pago");
    }
}