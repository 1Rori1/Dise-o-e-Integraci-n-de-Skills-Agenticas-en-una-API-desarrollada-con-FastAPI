# api/routes.py
import os
# pyrefly: ignore [missing-import]
from fastapi import APIRouter, HTTPException
# pyrefly: ignore [missing-import]
from pydantic import BaseModel

router = APIRouter()

class PromptRequest(BaseModel):
    user_input: str
    location: str

def load_agent_skill():
    # Integra explícitamente la skill leyendo el archivo para forzar el comportamiento del agente
    skill_path = os.path.join(".github", "skills", "SKILL.md")
    if not os.path.exists(skill_path):
        # Fallback to root skills folder if .github path doesn't exist
        skill_path = os.path.join("skills", "SKILL.md")
        if not os.path.exists(skill_path):
            return "Directiva por defecto."
    
    with open(skill_path, "r", encoding="utf-8") as f:
        return f.read()

@router.post("/analyze-nightlife")
async def analyze_nightlife_prompt(request: PromptRequest):
    if not request.user_input:
        raise HTTPException(status_code=400, detail="El prompt no puede estar vacío.")
    
    # Se inyecta la semántica de la skill en el flujo de ejecución
    agent_directive = load_agent_skill()
    
    return {
        "status": "success",
        "agent_context": "Evaluación condicionada por skill propia",
        "location": request.location,
        "applied_rules": agent_directive[:200] + "..." 
    }