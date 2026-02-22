import base64

from fastapi import FastAPI, Query, Response
from fastapi.middleware.cors import CORSMiddleware
from server.orchestrator import run_query

# Initialize FastAPI app
app = FastAPI(
    title="MCP Servers API",
    description="Unified API for multi-service orchestration",
    version="1.0.0"
)

# Enable CORS so the frontend dashboard can call the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Allow all origins for hackathon demo
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root endpoint for quick health check
@app.get("/")
def root():
    return {"message": "MCP Servers API is running!"}

# Query endpoint
@app.get("/query")
def query_service(
    service: str = Query(..., description="Service name (wayback, perplexity, omnisearch)"),
    q: str = Query(..., description="Query string")
):
    """
    Run a query against a specific service.
    Example: /query?service=wayback&q=example.com
    """
    result = run_query(service, q)

    # Pinterest now returns multiple images as JSON
    return result