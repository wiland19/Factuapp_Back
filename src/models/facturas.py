from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.sql import func
from src.models import Base, session

class Facturas(Base):
    __tablename__ = 'facturas'

    id = Column(Integer, primary_key=True)
    numero = Column(String(50), unique=True, nullable=False)
    cliente_id = Column(Integer, ForeignKey('clientes.id'), nullable=False)
    vendedor_id = Column(Integer, ForeignKey('vendedores.id'), nullable=False)
    total = Column(Float, nullable=False)
    fecha = Column(DateTime, server_default=func.now())

    def __init__(self, numero, cliente_id, vendedor_id, total):
        self.numero = numero
        self.cliente_id = cliente_id
        self.vendedor_id = vendedor_id
        self.total = total

    def save(self):
        session.add(self)
        session.commit()

    @staticmethod
    def get():
        return session.query(Facturas).all()

    @staticmethod
    def get_by_id(id):
        return session.query(Facturas).filter_by(id=id).first()

    def delete(self):
        session.delete(self)
        session.commit()
        
    def to_dict(self):
        return {column.name: getattr(self, column.name) for column in self.__table__.columns}