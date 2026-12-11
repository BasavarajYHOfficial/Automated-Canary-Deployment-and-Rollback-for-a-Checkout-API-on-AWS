from fastapi import FastAPI

app = FastAPI(title="Checkout API")


@app.get("/health")
def health():
    return {"status": "up"}