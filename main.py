from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

db = {
    "alice": {"pin": "1111", "bank_balance": 1000},
    "bob": {"pin": "2222", "bank_balance": 500}
}

class AuthRequest(BaseModel):
    name: str
    pin_number: str

class DepositRequest(BaseModel):
    name: str
    amount: int

class TransferRequest(BaseModel):
    sender_name: str
    recipient_name: str
    amount: int

@app.get("/")
async def root():
    return {"message": "Welcome to My Bank API!"}


@app.post("/authenticate")
async def authenticate(request: AuthRequest):
    user = db.get(request.name)
    if not user:
        raise HTTPException(status_code=404, detail={"error": "User not found"})
    
    if user["pin"] != request.pin_number:
        raise HTTPException(status_code=401, detail={"error": "Invalid PIN"})
    
    return {
        "message": "Authenticated successfully",
        "name": request.name,
        "bank_balance": user["bank_balance"]
    }

@app.post("/deposit")
async def deposit(request: DepositRequest):
    user = db.get(request.name)
    if not user:
        raise HTTPException(status_code=404, detail={"error": "User not found"})
    
    user["bank_balance"] += request.amount
    
    return {
        "message": "Amount deposited successfully",
        "name": request.name,
        "new_balance": user["bank_balance"]
    }

@app.post("/bank-transfer")
async def bank_transfer(request: TransferRequest):
    sender = db.get(request.sender_name)
    if not sender:
        raise HTTPException(status_code=404, detail={"error": "Sender not found"})
        
    recipient = db.get(request.recipient_name)
    if not recipient:
        raise HTTPException(status_code=404, detail={"error": "Recipient not found"})

    if sender["bank_balance"] < request.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")
        
    sender["bank_balance"] -= request.amount
    recipient["bank_balance"] += request.amount
    
    return {
        "message": "Transfer successful",
        "sender_new_balance": sender["bank_balance"],
        "recipient_new_balance": recipient["bank_balance"]
    }
