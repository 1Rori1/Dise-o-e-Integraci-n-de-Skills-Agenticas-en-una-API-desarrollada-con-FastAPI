# main.py
import uvicorn
from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="Nightlife Agent API")
app.include_router(router, prefix="/api/v1")

# Intercepta la ejecución directa (cuando usas el botón "Run and Debug") para levantar el servidor
if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)