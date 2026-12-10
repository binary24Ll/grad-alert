from fastapi import FastAPI

app = FastAPI(title="Grad Alert API")

@app.get("/health")
async def health_check():
    return {"status": "ok"}