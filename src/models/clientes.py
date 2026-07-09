from sqlalchemy import Column, Integer, String, Enum , Date ,DateTime
from sqlalchemy.sql import func
from src.models import Base, session

class Clientes(Base):
    __tablename__ = 'clientes'

    id = Column(Integer, primary_key=True)
    tipo_identificacion = Column(Enum("CC", "NIT", "TI", "CE", name="tipo_id"),nullable=False)
    documento = Column(String(50), unique=True, nullable=False)
    nombre = Column(String(255), nullable=False)
    direccion = Column(String(255), nullable=False)
    telefono = Column(String(20), nullable=False)
    fecha_nacimiento = Column(Date, nullable= True)
    email = Column(String(255), unique=True, nullable=False)
    fecha_creacion = Column(DateTime, server_default=func.now())

    def __init__(self, tipo_identificacion, documento, nombre, direccion, telefono, fecha_nacimiento, email):
        self.tipo_identificacion = tipo_identificacion
        self.documento = documento
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.fecha_nacimiento = fecha_nacimiento
        self.email = email
    
    def save(self):
        session.add(self)
        session.commit()

    def get():
        clientes = session.query(Clientes).all()
        return clientes
    
    def get_by_id(id):
        cliente = session.query(Clientes).filter_by(id=id).first()
        return cliente

    def delete(self):
        session.delete(self)
        session.commit()
        
    def to_dict(self):
        return {column.name: getattr(self, column.name) for column in self.__table__.columns}