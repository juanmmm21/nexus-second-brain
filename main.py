import os
import sys
import time
import math
import logging
from typing import Dict, List, Any, Tuple, Optional
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

# Configurar path para importar dependencias de proyectos hermanos (Interlinking)
sys.path.append(os.path.abspath("../llm-observability-tracer"))
sys.path.append(os.path.abspath("../nano-vector-db"))
sys.path.append(os.path.abspath("../semantic-chunking-engine"))
sys.path.append(os.path.abspath("../knowledge-graph-extractor"))
sys.path.append(os.path.abspath("../orchestra-agents"))

# Intentamos importar el trazador de observabilidad oficial
try:
    from tracer import tracer, trace_span
    logger_observability = True
except ImportError:
    # Fallback si no está disponible el proyecto hermano
    logger_observability = False
    def trace_span(name=None):
        def decorator(func):
            return func
        return decorator
    class MockTracer:
        def start_span(self, name, inputs=None, metadata=None): pass
        def end_span(self, outputs=None, error=None, metadata_update=None): pass
        def clear(self): pass
        def get_trace_tree(self): return []
    tracer = MockTracer()

# Inicialización de FastAPI
app = FastAPI(title="Nexus Second Brain - AI Core Infra SPA")

# Modelos de Datos para Peticiones
class NoteRequest(BaseModel):
    title: str = Field(..., min_length=1)
    content: str = Field(..., min_length=1)

class QueryRequest(BaseModel):
    query: str = Field(..., min_length=1)

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)


# Base de datos en memoria para la demostración
notes_db: List[Dict[str, Any]] = []
knowledge_graph = {
    "nodes": [
        {"id": "Nexus", "group": 1, "type": "root", "val": 20},
        {"id": "IA Infrastructure", "group": 1, "type": "concept", "val": 15}
    ],
    "links": [
        {"source": "Nexus", "target": "IA Infrastructure", "value": 2}
    ]
}

# Variable global para guardar la última traza
last_trace: List[Dict[str, Any]] = []
