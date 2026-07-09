from flask import Flask
from src.models import Base, engine
from src.models.clientes import Clientes
from src.models.vendedores import Vendedores
from src.models.productos import Productos
from src.models.facturas import Facturas
from src.models.detalle_factura import DetalleFactura
from src.models.categorias import Categorias
from src.routes import all_blueprints



app = Flask(__name__)

Base.metadata.create_all(engine)

prefix = '/api/v1'
for bp in all_blueprints:
    print(bp)
    url_prefix=f'{prefix}/{bp.name}'
    print(url_prefix)
    app.register_blueprint(bp, url_prefix=url_prefix)

if __name__ == '__main__':
    app.run(debug=True)

print("BLUEPRINTS CARGADOS:")
for bp in all_blueprints:
    print(bp.name)