# main.py
# pyrefly: ignore [missing-import]
from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="Nightlife Agent API", description="API para evaluación de zonas de entretenimiento")

app.include_router(router, prefix="/api/v1")