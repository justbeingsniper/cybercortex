from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import simulations, graph, reports

app = FastAPI(title="CyberCortex API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(simulations.router, prefix="/api/simulations", tags=["simulations"])
app.include_router(graph.router, prefix="/api/graph", tags=["graph"])
app.include_router(reports.router, prefix="/api/reports", tags=["reports"])

@app.get("/api/health")
async def health():
    return {"status": "ok"}
