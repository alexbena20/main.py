from pydantic import BaseModel
from typing import Optional

class VeterinarioCreate(BaseModel):
    nombres:str
    apellidos:str
    especialidad:Optional[str] = None
    telefono: Optional[str] = None
    email: Optional[str] = None
    
class VeterinarioResponse(BaseModel):
    id_veterinario:int
    nombres:str
    apellidos:str
    especialidad:Optional[str] = None
    telefono: Optional[str] = None
    email: Optional[str] = None
    
    class Config:
        from_attributes = True
        
    
    