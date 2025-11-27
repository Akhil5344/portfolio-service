# Save as portfolio-service/main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, List, Optional
import uvicorn

app = FastAPI()

# --- Data Models (using Pydantic) ---
class Holding(BaseModel):
    symbol: str # e.g., "TSLA", "GOOG"
    quantity: int
    purchase_price: float
    current_price: Optional[float] = None # Will be fetched from Quote Service
    
class Portfolio(BaseModel):
    user_id: int
    holdings: List[Holding]

# --- In-Memory Mock Database ---
# {user_id: Portfolio object}
MOCK_DB: Dict[int, Portfolio] = {
    1: Portfolio(user_id=1, holdings=[
        Holding(symbol="AAPL", quantity=10, purchase_price=150.0),
        Holding(symbol="MSFT", quantity=5, purchase_price=300.0)
    ])
}

# --- API Endpoints ---
@app.get("/portfolio/{user_id}", response_model=Portfolio)
def get_user_portfolio(user_id: int):
    """Retrieves a user's entire portfolio."""
    if user_id not in MOCK_DB:
        raise HTTPException(status_code=404, detail="User not found")
    # In a real app, you would fetch current prices from the Quote Service here
    return MOCK_DB[user_id]

@app.post("/portfolio/buy")
def buy_stock(user_id: int, holding: Holding):
    """Adds a new holding or increases quantity."""
    # Basic logic to add/update stock holding for the user
    if user_id not in MOCK_DB:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Logic to update holding quantity/average price would go here
    MOCK_DB[user_id].holdings.append(holding)
    return {"message": "Stock purchased successfully"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
