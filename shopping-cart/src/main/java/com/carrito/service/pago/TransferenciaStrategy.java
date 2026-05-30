package com.carrito.service.pago;

import com.carrito.model.PagoRequest;
import org.springframework.stereotype.Component;

@Component
public class TransferenciaStrategy implements PagoStrategy {
    
    @Override
    public boolean procesarPago(PagoRequest pagoRequest, Double monto) {
        // Validaciones de transferencia
        // Simular procesamiento de transferencia bancaria
        System.out.println("Procesando pago de $" + monto + " mediante transferencia bancaria");
        System.out.println("Se ha generado un código de referencia para la transferencia");
        
        // Generar código de referencia
        String referencia = "TRF-" + System.currentTimeMillis();
        System.out.println("Referencia: " + referencia);
        
        return true;
    }
    
    @Override
    public String getNombreMetodo() {
        return "TRANSFERENCIA";
    }
}