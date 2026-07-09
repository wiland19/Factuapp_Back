from sqlalchemy import Column,DateTime, Integer, String, Float, ForeignKey
from sqlalchemy.sql import func
from src.models import Base, session
from src.models.categorias import Categorias


class Productos(Base):
    __tablename__ = 'productos'

    id = Column(Integer, primary_key=True)
    codigo = Column(String(50), unique=True, nullable=False)
    nombre_producto = Column(String(255), nullable=False)
    descripcion = Column(String(255), nullable=False)
    precio_compra = Column(Float, nullable=False)
    precio_venta = Column(Float, nullable=False)
    unidad_medida = Column(String(3), nullable=False)
    fecha_entrada = Column(DateTime, server_default=func.now())
    stock = Column(Integer, nullable=False)
    estado = Column(String(20), nullable= False, default= 'Activo')
    id_categoria = Column(Integer, ForeignKey('categorias.id'), nullable=False)

    def __init__(self, codigo, nombre_producto, descripcion, precio_compra, precio_venta, unidad_medida, stock, id_categoria, estado = 'Activo'):
        self.codigo = codigo
        self.nombre_producto = nombre_producto
        self.descripcion = descripcion
        self.precio_compra = precio_compra
        self.precio_venta = precio_venta
        self.unidad_medida = unidad_medida
        self.stock = stock
        self.estado = estado
        self.id_categoria = id_categoria

    
    #crear
    def save(self):
        session.add(self)
        session.commit()

    #obtener todos
    def get():
        productos = session.query(Productos).all()
        return productos
    
    #obtener por id
    def get_by_id(id):
        producto = session.query(Productos).filter_by(id=id).first()
        return producto

    #actualizar
    def patch(self,data):
        for key, value in data.items():
            setattr(self, key, value)
        session.commit()
    
    
    #eliminar
    def delete(self):
        session.delete(self)
        session.commit()

    
    def to_dict(self):
        return {column.name: getattr(self, column.name) for column in self.__table__.columns}