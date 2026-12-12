import uvicorn 
from fastapi import FastAPI
from app.api.auth import router as auth_router
from app.api.rules import router as rules_router

app = FastAPI(title="Grad Alert API")

app.include_router(rules_router)

app.include_router(auth_router)


@app.get("/health")
async def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8001, reload=True)
