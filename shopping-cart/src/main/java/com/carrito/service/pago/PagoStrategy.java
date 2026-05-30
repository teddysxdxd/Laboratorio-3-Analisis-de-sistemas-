package com.carrito.service.pago;

import com.carrito.model.PagoRequest;

public interface PagoStrategy {
    boolean procesarPago(PagoRequest pagoRequest, Double monto);
    String getNombreMetodo();
}