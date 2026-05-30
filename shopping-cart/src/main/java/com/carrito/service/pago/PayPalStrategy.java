package com.carrito.service.pago;

import com.carrito.model.PagoRequest;
import org.springframework.stereotype.Component;

@Component
public class PayPalStrategy implements PagoStrategy {
    
    @Override
    public boolean procesarPago(PagoRequest pagoRequest, Double monto) {
        // Validaciones de PayPal
        if (pagoRequest.getEmail() == null || !pagoRequest.getEmail().contains("@")) {
            return false;
        }
        
        // Simular procesamiento de pago con PayPal
        System.out.println("Procesando pago de $" + monto + " con PayPal");
        System.out.println("Email: " + pagoRequest.getEmail());
        
        return true;
    }
    
    @Override
    public String getNombreMetodo() {
        return "PAYPAL";
    }
}