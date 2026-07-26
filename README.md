# MARS FastAPI Service

Servicio backend en **FastAPI** para consultar datos de PostgreSQL en Supabase (`db.pleqwaeknfuruuynkrov.supabase.co`).

## Instalación y Ejecución Local

1. **Crear entorno virtual e instalar dependencias**:
   ```bash
   cd mars-fastapi
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Iniciar el servidor en modo desarrollo**:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

3. **Endpoints disponibles**:
   - `GET /`: Estado del servicio y rutas
   - `GET /api/portada`: Ejecuta `SELECT * FROM mars.portada LIMIT 1`
   - `GET /docs`: Documentación interactiva de Swagger UI
