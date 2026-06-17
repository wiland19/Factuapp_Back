# generar modulos de python __python__.py
# conexion con base de datos y librerias
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import pymysql


#iniciarlizar un motor de conexion de la base de datos
engine = create_engine("mysql+pymysql://root@localhost:3306/Factushop?charset=utf8mb4")

connection = engine.connect()

Session = sessionmaker(bind=engine)

session = Session()

Base = declarative_base()
Base.metadata.bind = engine
