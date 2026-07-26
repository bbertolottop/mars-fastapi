from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import get_db

app = FastAPI(
    title="MARS FastAPI Service",
    description="Servicio FastAPI para consultar datos de PostgreSQL Supabase (tabla mars.portada)",
    version="1.0.0"
)

# Configurar CORS para permitir comunicación con el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {
        "status": "online",
        "service": "MARS FastAPI",
        "endpoints": {
            "portada_limit_1": "/api/portada",
            "docs": "/docs"
        }
    }

@app.get("/api/portada")
def get_portada_registro(db: Session = Depends(get_db)):
    """
    Servicio que rescata 1 registro de la tabla mars.portada.
    Ejecuta: SELECT * FROM mars.portada LIMIT 1;
    """
    try:
        # Consulta principal: mars.portada
        try:
            result = db.execute(text("SELECT * FROM mars.portada LIMIT 1"))
            row = result.mappings().first()
            if row:
                return dict(row)
        except Exception as e_mars:
            db.rollback()
            # Fallback en caso de que esté en el esquema público (portada)
            result = db.execute(text("SELECT * FROM portada LIMIT 1"))
            row = result.mappings().first()
            if row:
                return dict(row)
            raise e_mars

        raise HTTPException(status_code=404, detail="No se encontraron registros en la tabla portada.")
    except HTTPException as http_ex:
        raise http_ex
    except Exception as err:
        raise HTTPException(status_code=500, detail=f"Error al consultar la base de datos: {str(err)}")
