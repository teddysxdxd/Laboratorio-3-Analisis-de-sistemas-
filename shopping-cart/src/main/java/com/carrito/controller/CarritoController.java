package com.carrito.controller;

import com.carrito.model.Carrito;
import com.carrito.service.CarritoService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.Map;

@RestController
@RequestMapping("/api/carrito")
public class CarritoController {
    
    @Autowired
    private CarritoService carritoService;
    
    @PostMapping("/agregar")
    public ResponseEntity<Carrito> agregarProducto(@RequestBody Map<String, Object> request) {
        Long carritoId = request.get("carritoId") != null ? 
            Long.valueOf(request.get("carritoId").toString()) : null;
        Long productoId = Long.valueOf(request.get("productoId").toString());
        Integer cantidad = Integer.valueOf(request.get("cantidad").toString());
        
        Carrito carrito = carritoService.agregarProducto(carritoId, productoId, cantidad);
        return ResponseEntity.ok(carrito);
    }
    
    @GetMapping("/{carritoId}")
    public ResponseEntity<Carrito> obtenerCarrito(@PathVariable Long carritoId) {
        Carrito carrito = carritoService.obtenerCarrito(carritoId);
        if (carrito != null) {
            return ResponseEntity.ok(carrito);
        }
        return ResponseEntity.notFound().build();
    }
    
    @DeleteMapping("/{carritoId}/vaciar")
    public ResponseEntity<Void> vaciarCarrito(@PathVariable Long carritoId) {
        carritoService.vaciarCarrito(carritoId);
        return ResponseEntity.ok().build();
    }
}