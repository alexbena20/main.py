from sqlalchemy import Column, Integer, String, TIMESTAMP, text
from basedatos import Base

class Veterinarios(Base):
    __tablename__ = "veterinarios"
    id_veterinario = Column(Integer,primary_key = True, index=True)
    nombres = Column(String,nullable =False)
    apellidos= Column(String,nullable =False)
    especialidad= Column(String,nullable =False)
    telefono= Column(String,nullable =False)
    email= Column(String,nullable =False)
    fecha_registro = Column(TIMESTAMP, server_default = text("CURRENT_TIMESTAMP"))