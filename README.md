# Nexus Second Brain

El producto final integrado del ecosistema **ai-core-infra**. Consiste en una aplicacion web Single Page Application (SPA) moderna y receptiva disenada con una estetica premium en Dark Mode (con degradados de neon violeta y efectos de Glassmorphism) que unifica bajo una misma interfaz de control todas las capacidades modulares desarrolladas en la infraestructura.

## Integracion y Cooperacion de Modulos (Interlinking)

La aplicacion centraliza y demuestra la interconexion de los siguientes submódulos logicos:

1.  **Procesamiento e Ingesta:** Segmenta las notas cargadas mediante el `semantic-chunking-engine`.
2.  **Representacion y Busqueda:** Almacena e indexa los vectores resultantes mediante aproximacion HNSW en `nano-vector-db` habilitando busquedas hibridas.
3.  **Grafos de Conocimiento:** Procesa los textos mediante `knowledge-graph-extractor` para construir un mapa de conexiones semanticas y servir relaciones a una visualizacion interactiva en tiempo real impulsada por D3.js.
4.  **Agente Conversacional:** Provee un Chat interactivo con streaming de tokens simulando el bucle ReAct de `orchestra-agents`, acoplado a la capa de retencion de `agentic-memory-layer`.
5.  **Cortafuegos Guardrails:** Intercepta la mensajeria mediante `llm-guardrails-shield` bloqueando inyecciones y fugas de llaves de API.
6.  **Observabilidad:** Instrumenta cada endpoint y flujo logico utilizando decoradores y gestores de contexto de `llm-observability-tracer` para renderizar un Flame Graph interactivo en vivo de los Spans en ejecucion (detallando latencias, tokens y costos).

## Especificaciones Tecnicas de la UI Premium

*   **Mapa del Grafo Interactivo:** Una visualizacion interactiva en D3.js con simulacion de fuerzas fisicas. Permite arrastrar nodos y hacer zoom, diferenciando por colores las notas, conceptos y categorias.
*   **Flame Graph Dashboard:** Un panel de telemetria en tiempo real que dibuja barras de duracion en vivo para cada paso interno de procesamiento, indicando con colores verde/rojo estados de exito o fallas de ejecucion.
*   **Consola de Chat Fluida:** Un feed conversacional con burbujas de mensajeria y streaming de caracteres mediante Server-Sent Events (SSE).

## Requisitos de Instalacion

*   Python 3.8 o superior
*   FastAPI
*   Uvicorn
*   SSE-Starlette
*   Pydantic

Para instalar las dependencias locales en su entorno virtual, ejecute:

```bash
pip install -r requirements.txt
```

## Pruebas y Verificacion

1.  **Ejecutar la suite de pruebas unitarias:**
    ```bash
    python -m unittest test_nexus.py
    ```
2.  **Lanzar la aplicacion localmente:**
    ```bash
    python example.py
    ```
    El script pre-polulara la base de datos con tres notas iniciales estructuradas (creando el grafo de conceptos por defecto) y levantara el servidor web FastAPI local.
    
    Abra su navegador e ingrese a:
    *   **http://127.0.0.1:8000**
