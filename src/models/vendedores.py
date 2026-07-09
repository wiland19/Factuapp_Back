from sqlalchemy import Column, Integer, String
from src.models import Base, session


class Vendedores(Base):
    __tablename__ = 'vendedores'

    id = Column(Integer, primary_key=True)
    codigo = Column(String(20), unique=True, nullable=False)
    nombre = Column(String(255), nullable=False)
    documento = Column(String(50), unique=True, nullable=False)
    telefono = Column(String(20), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    estado = Column(String(20), default='Activo')

    def __init__(self, codigo, nombre, documento,  telefono, email, estado = 'Activo'):
        self.codigo = codigo
        self.nombre = nombre
        self.documento = documento
        self.telefono = telefono
        self.email = email
        self.estado = estado

    def save(self):
        session.add(self)
        session.commit()

    @staticmethod
    def get():
        return session.query(Vendedores).all()

    @staticmethod
    def get_by_id(id):
        return session.query(Vendedores).filter_by(id=id).first()

    def delete(self):
        session.delete(self)
        session.commit()
        
    def to_dict(self):
        return {column.name: getattr(self, column.name) for column in self.__table__.columns}
    
    
        
