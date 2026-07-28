from basedatos import obtenerBaseDatos
from fastapi import FastAPI, HTTPException
from fastapi import Depends
from models import Veterinarios
from sqlalchemy.orm import Session
from schema import VeterinarioCreate, VeterinarioResponse

app = FastAPI(
    title="Api de gestion de veterinarias",
    version="1.0"
)

@app.get("/")
def inicio():
    return {
        "Servicio activo!"
    }
    
    
@app.get("/veterinario",
        response_model = list[VeterinarioResponse]
        )
def listado_veterinario(db : Session = Depends(obtenerBaseDatos)):
    return db.query(Veterinarios).all()


@app.post("/veterinario",
          response_model = VeterinarioResponse,
          status_code=200
         )
def guardarnuevo(datos : VeterinarioCreate , db : Session = Depends(obtenerBaseDatos)):

            try:
                fila = Veterinarios(
                    nombres = datos.nombres,
                    apellidos = datos.apellidos,
                    especialidad = datos.especialidad,
                    telefono = datos.telefono,
                    email = datos.email
                    )
                
                db.add(fila)
                print(fila) 

                db.commit()
                print("Transaccion confirmanda")

                db.refresh(fila)
                
                return fila
            except:
                db.rollback()
                print("Transaccion revertida")
                return HTTPException(status_code=500, detail="Error al insertar en la base de datos")