from fastapi import FastAPI
from datetime import datetime, timezone
from routers.job import router

app = FastAPI()
app.include_router(router)

@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "message": "API is healthy and running."
    }