import fastapi

app = fastapi.FastAPI(title="Smart Inventory API" , version="1.0.0")

@app.get("/health")
def status():
    return {"status": "ok" , "version": "1.0.0"}



