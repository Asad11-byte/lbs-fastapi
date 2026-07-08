from fastapi import FastAPI
from router import router as library_router

app = FastAPI(
    title="Library Record Api",
    description="A tiny FastAPI + Pydantic implementation using a JSON file as the datastore.",
    version="3.0.0"
)

app.include_router(library_router, prefix="/api/v1")

@app.get("/", tags=["System Check"])
async def root():
    return {"status": "online", "interactive_documentation": "/docs"}