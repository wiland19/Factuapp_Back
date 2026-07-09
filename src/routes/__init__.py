from .productos_routes import productos_bp
from .categorias_routes import categorias_bp
from .clientes_routes import clientes_bp
from .vendedores_routes import vendedores_bp
from .detalle_factura_routes import detalle_factura_bp
from .facturas_routes import facturas_bp



# Agrupamos todos los componentes en una lista iterable
all_blueprints = [
    productos_bp,
    categorias_bp,
    clientes_bp,
    vendedores_bp,
    detalle_factura_bp,
    facturas_bp
  
    
]