package com.carrito.service;

import com.carrito.model.*;
import com.carrito.repository.CarritoRepository;
import com.carrito.repository.PedidoRepository;
import com.carrito.repository.ProductoRepository;
import com.carrito.service.pago.PagoContext;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.time.LocalDateTime;
import java.util.UUID;

@Service
public class PedidoService {
    
    @Autowired
    private PedidoRepository pedidoRepository;
    
    @Autowired
    private CarritoRepository carritoRepository;
    
    @Autowired
    private ProductoRepository productoRepository;
    
    @Autowired
    private PagoContext pagoContext;
    
    @Autowired
    private CarritoService carritoService;
    
    @Transactional
    public Pedido realizarPedido(Long carritoId, PagoRequest pagoRequest) {
        Carrito carrito = carritoRepository.findById(carritoId)
            .orElseThrow(() -> new RuntimeException("Carrito no encontrado"));
        
        if (carrito.getItems().isEmpty()) {
            throw new RuntimeException("El carrito está vacío");
        }
        
        // Procesar pago con el patrón Strategy
        boolean pagoExitoso = pagoContext.ejecutarPago(
            pagoRequest.getMetodoPago(),
            pagoRequest,
            carrito.getTotal()
        );
        
        if (!pagoExitoso) {
            throw new RuntimeException("Error en el procesamiento del pago");
        }
        
        // Crear pedido
        Pedido pedido = new Pedido();
        pedido.setNumeroOrden("ORD-" + UUID.randomUUID().toString().substring(0, 8).toUpperCase());
        pedido.setFecha(LocalDateTime.now());
        pedido.setTotal(carrito.getTotal());
        pedido.setMetodoPago(pagoRequest.getMetodoPago());
        pedido.setEstado("PAGADO");
        
        // Crear detalles del pedido y actualizar stock
        for (ItemCarrito item : carrito.getItems()) {
            DetallePedido detalle = new DetallePedido();
            detalle.setPedido(pedido);
            detalle.setProductoNombre(item.getProducto().getNombre());
            detalle.setCantidad(item.getCantidad());
            detalle.setPrecio(item.getProducto().getPrecio());
            detalle.setSubtotal(item.getSubtotal());
            pedido.getDetalles().add(detalle);
            
            // Actualizar stock
            Producto producto = item.getProducto();
            producto.setStock(producto.getStock() - item.getCantidad());
            productoRepository.save(producto);
        }
        
        Pedido pedidoGuardado = pedidoRepository.save(pedido);
        
        // Vaciar carrito
        carritoService.vaciarCarrito(carritoId);
        
        return pedidoGuardado;
    }
    
    public Pedido obtenerPedido(Long pedidoId) {
        return pedidoRepository.findById(pedidoId).orElse(null);
    }
}