from fastapi import FastAPI
from router import router as library_router

app = FastAPI(
    title="Library Records API",
    description="A tiny FastAPI + Pydantic tutorial using a JSON file as the datastore.",
    version="1.0.0",
)
app.include_router(library_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"status": "online", "docs": "/docs"}