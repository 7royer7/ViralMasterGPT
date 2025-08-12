# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="ViralMasterGPT API",
    description="Backend para automatización de contenido viral",
    version="1.0.0"
)

# Permitir acceso desde Flutter (localhost:3000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "healthy", "message": "Bienvenido a ViralMasterGPT"}

@app.get("/health")
def health():
    return {"status": "ok"}