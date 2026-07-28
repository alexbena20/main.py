from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

SERVIDOR = os.getenv("DB_SERVER")
USUARIO = os.getenv("DB_USER")
CLAVE = os.getenv("DB_PASSWORD")
PUERTO = os.getenv("DB_PORT")
BASEDATOS = os.getenv("DB_DATABASE")

DATABASE_URL= ( 
               "mysql+pymysql://" + 
               USUARIO + ":" + CLAVE + "@" + 
               SERVIDOR + ":" + PUERTO + "/" + BASEDATOS )

engine = create_engine(DATABASE_URL, pool_pre_ping = True)

SessionLocal = sessionmaker( 
    autoflush = True,
    bind = engine
)

Base = declarative_base()

def obtenerBaseDatos():
    db = SessionLocal()
    try:
        yield db
    except:
        print("Error al conectar base de datos")
    finally:
        db.close()
        