from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Checkout API")


@app.get("/health")
def health():
    return {"status": "up"}

class OrderRequest(BaseModel):
    amount_paise: int = Field(gt=0, strict=True)
    discount_percent: int = Field(default=0, ge=0, le=100, strict=True)

@app.post("/orders")
def create_order(order: OrderRequest):
    remaining_percent = 100 - order.discount_percent
    total_paise = (order.amount_paise * remaining_percent + 50) // 100

    return {"currency": "INR", "total_paise": total_paise}