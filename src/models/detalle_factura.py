from sqlalchemy import Column, Integer, Float, ForeignKey
from src.models import Base, session

class DetalleFactura(Base):
    __tablename__ = 'detalle_factura'

    id = Column(Integer, primary_key=True)
    factura_id = Column(Integer, ForeignKey('facturas.id'), nullable=False)
    producto_id = Column(Integer, ForeignKey('productos.id'), nullable=False)
    cantidad = Column(Integer, nullable=False)
    precio_unitario = Column(Float, nullable=False)

   
    def __init__(self, factura_id, producto_id, cantidad, precio_unitario):
        self.factura_id = factura_id
        self.producto_id = producto_id
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario
    
    @property
    def subtotal(self):
        return self.cantidad * self.precio_unitario

    def save(self):
        session.add(self)
        session.commit()

    @staticmethod
    def get():
        return session.query(DetalleFactura).all()

    @staticmethod
    def get_by_id(id):
        return session.query(DetalleFactura).filter_by(id=id).first()

    def delete(self):
        session.delete(self)
        session.commit()
        
    def to_dict(self):
        return {column.name: getattr(self, column.name) for column in self.__table__.columns}