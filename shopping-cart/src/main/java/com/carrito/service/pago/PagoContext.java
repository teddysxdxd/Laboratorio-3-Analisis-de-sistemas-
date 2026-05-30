package com.carrito.service.pago;

import com.carrito.model.PagoRequest;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

@Component
public class PagoContext {
    
    private final Map<String, PagoStrategy> estrategias = new ConcurrentHashMap<>();
    
    @Autowired
    public PagoContext(TarjetaCreditoStrategy tarjetaCreditoStrategy,
                       PayPalStrategy payPalStrategy,
                       TransferenciaStrategy transferenciaStrategy) {
        registrarEstrategia(tarjetaCreditoStrategy);
        registrarEstrategia(payPalStrategy);
        registrarEstrategia(transferenciaStrategy);
    }
    
    public void registrarEstrategia(PagoStrategy strategy) {
        estrategias.put(strategy.getNombreMetodo(), strategy);
    }
    
    public boolean ejecutarPago(String metodoPago, PagoRequest request, Double monto) {
        PagoStrategy strategy = estrategias.get(metodoPago);
        if (strategy == null) {
            throw new IllegalArgumentException("Método de pago no soportado: " + metodoPago);
        }
        return strategy.procesarPago(request, monto);
    }
}