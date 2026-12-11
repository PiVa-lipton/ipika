from fastapi import FastAPI

app = FastAPI(title="Student REST Service")

@app.get("/")
def root():
    return {"status": "ok", "service": "rest-service"}

@app.get("/health")
def health():
    return {"health": "healthy"}
