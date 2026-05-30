package com.carrito.service.pago;

import com.carrito.model.PagoRequest;
import org.springframework.stereotype.Component;

@Component
public class TarjetaCreditoStrategy implements PagoStrategy {
    
    @Override
    public boolean procesarPago(PagoRequest pagoRequest, Double monto) {
        // Validaciones de tarjeta de crédito
        if (pagoRequest.getNumeroTarjeta() == null || pagoRequest.getNumeroTarjeta().length() < 16) {
            return false;
        }
        if (pagoRequest.getCvv() == null || pagoRequest.getCvv().length() < 3) {
            return false;
        }
        
        // Simular procesamiento de pago con tarjeta
        System.out.println("Procesando pago de $" + monto + " con tarjeta de crédito");
        System.out.println("Tarjeta: " + pagoRequest.getNumeroTarjeta());
        System.out.println("Titular: " + pagoRequest.getTitular());
        
        // Simular éxito
        return true;
    }
    
    @Override
    public String getNombreMetodo() {
        return "TARJETA_CREDITO";
    }
}