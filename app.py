from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List
from sqlalchemy import create_engine, Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
import datetime
import os

app = FastAPI()

# Database setup
DATABASE_URL = "sqlite:///./finance_tracker.db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Models
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    amount = Column(Float)
    category = Column(String)
    date = Column(DateTime, default=datetime.datetime.utcnow)
    description = Column(String)
    user = relationship("User")

class Budget(Base):
    __tablename__ = "budgets"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    category = Column(String)
    limit = Column(Float)
    current_spending = Column(Float)
    user = relationship("User")

# Create tables
Base.metadata.create_all(bind=engine)

# Pydantic models
class TransactionCreate(BaseModel):
    user_id: int
    amount: float
    category: str
    date: datetime.datetime
    description: str

class BudgetUpdate(BaseModel):
    user_id: int
    category: str
    limit: float

# Dependency
async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Seed data
@app.on_event("startup")
async def startup_event():
    db = SessionLocal()
    if not db.query(User).first():
        user = User(name="John Doe", email="john@example.com", password_hash="hashed_password")
        db.add(user)
        db.commit()
        db.refresh(user)
        transaction = Transaction(user_id=user.id, amount=100.0, category="Groceries", description="Weekly groceries")
        db.add(transaction)
        db.commit()
        budget = Budget(user_id=user.id, category="Groceries", limit=500.0, current_spending=100.0)
        db.add(budget)
        db.commit()
    db.close()

# Routes
@app.get("/", response_class=HTMLResponse)
async def read_dashboard():
    with open("templates/dashboard.html") as f:
        return f.read()

@app.get("/transactions", response_class=HTMLResponse)
async def read_transactions():
    with open("templates/transactions.html") as f:
        return f.read()

@app.get("/budget", response_class=HTMLResponse)
async def read_budget():
    with open("templates/budget.html") as f:
        return f.read()

@app.get("/insights", response_class=HTMLResponse)
async def read_insights():
    with open("templates/insights.html") as f:
        return f.read()

@app.get("/profile", response_class=HTMLResponse)
async def read_profile():
    with open("templates/profile.html") as f:
        return f.read()

@app.get("/api/users/{user_id}")
async def get_user(user_id: int, db: SessionLocal = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.post("/api/transactions")
async def create_transaction(transaction: TransactionCreate, db: SessionLocal = Depends(get_db)):
    db_transaction = Transaction(**transaction.dict())
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    return db_transaction

@app.get("/api/transactions", response_model=List[TransactionCreate])
async def get_transactions(user_id: int, db: SessionLocal = Depends(get_db)):
    transactions = db.query(Transaction).filter(Transaction.user_id == user_id).all()
    return transactions

@app.put("/api/budget")
async def update_budget(budget_update: BudgetUpdate, db: SessionLocal = Depends(get_db)):
    budget = db.query(Budget).filter(Budget.user_id == budget_update.user_id, Budget.category == budget_update.category).first()
    if budget is None:
        raise HTTPException(status_code=404, detail="Budget not found")
    budget.limit = budget_update.limit
    db.commit()
    db.refresh(budget)
    return budget

@app.get("/api/insights")
async def get_insights(user_id: int):
    # Placeholder for AI insights logic
    return {"insights": "AI-driven insights will be here."}

# Static files
app.mount("/static", StaticFiles(directory="static"), name="static")
