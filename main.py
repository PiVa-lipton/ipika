from fastapi import FastAPI

app = FastAPI(title="Student REST Service")

@app.get("/")
def root():
    return {"status": "ok", "service": "rest-service"}

@app.get("/health")
def health():
    return {"health": "healthy"}

@app.get("/info")
def get_info():
    return {"version": "1.0.0"}

@app.get("/items")
def get_items():
    return {"items": ["item1", "item2"]}

@app.get("/items/{item_id}")
def get_item(item_id: int):
    return {"item_id": item_id}

@app.get("/version")
def get_version():
    return {"version": "0.2.0", "strategy": "SemVer"}
