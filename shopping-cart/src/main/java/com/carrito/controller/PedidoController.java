package com.carrito.controller;

import com.carrito.model.PagoRequest;
import com.carrito.model.Pedido;
import com.carrito.service.PedidoService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.Map;

@RestController
@RequestMapping("/api/pedidos")
public class PedidoController {
    
    @Autowired
    private PedidoService pedidoService;
    
    @PostMapping("/realizar")
    public ResponseEntity<?> realizarPedido(@RequestBody PagoRequest pagoRequest) {
        try {
            Pedido pedido = pedidoService.realizarPedido(pagoRequest.getCarritoId(), pagoRequest);
            return ResponseEntity.ok(pedido);
        } catch (RuntimeException e) {
            return ResponseEntity.badRequest().body(Map.of("error", e.getMessage()));
        }
    }
    
    @GetMapping("/{pedidoId}")
    public ResponseEntity<Pedido> obtenerPedido(@PathVariable Long pedidoId) {
        Pedido pedido = pedidoService.obtenerPedido(pedidoId);
        if (pedido != null) {
            return ResponseEntity.ok(pedido);
        }
        return ResponseEntity.notFound().build();
    }
}