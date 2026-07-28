# sesion2_python — FastAPI + MySQL

Proyecto independiente (no empaquetado). Sin `pyproject.toml` ni `requirements.txt`.

## Dev server

```bash
uvicorn main:app --reload        # http://localhost:8000
```

Dependencies: `fastapi`, `uvicorn`, `sqlalchemy`, `pymysql`, `python-dotenv`, `pydantic`.

## Database

MySQL credenciales en `.env` (cargado vía `python-dotenv`). Sesiones inyectadas con `Depends(obtenerBaseDatos)`.

## Conventions

- Nombres en español (variables, funciones, modelos, endpoints).
- `snake_case` (PEP 8).
- Pydantic v2: `from_attributes = True` en schemas de respuesta.
- Sin tests, sin linter, sin formateador configurados.

## Known bug

`main.py:34` — `Veterinarios(nombre=...)` debería ser `nombres=...` (el campo del modelo es `nombres`).
