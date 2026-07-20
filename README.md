# Diseño e Integración de Skills Agenticas en una API desarrollada con FastAPI

# Nightlife Agent API

## Funcionalidad de la API
API desarrollada en FastAPI que expone el endpoint `/api/v1/analyze-nightlife` para procesar consultas sobre zonas de entretenimiento, manteniendo modularidad mediante el uso de `APIRouter`.

## Propósito y funcionamiento de la skill
Ubicada en `.github/skills/SKILL.md`, la skill dicta reglas estrictas de validación. Funciona como un inyector de contexto semántico que el código de la API lee y carga en la memoria del agente.

## Cómo la skill modifica o personaliza el comportamiento del agente
La integración obliga al agente a abandonar la generación de texto estándar. Al leer físicamente el archivo `SKILL.md`, el agente restringe sus recomendaciones, prioriza la seguridad local y aplica los filtros de ambiente especificados en los metadatos.

## Evidencia del uso consciente de herramientas de IA
Se utilizó IA para establecer el andamiaje estructural de FastAPI y redactar la semántica de la skill. Para evitar copiar código estándar, se modificó manualmente la ruta para leer explícitamente el archivo físico mediante el módulo `os`, demostrando un criterio técnico superior en la integración de la directiva.