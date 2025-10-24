from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import date

# Auth
class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6)

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserOut(BaseModel):
    id: int
    email: EmailStr
    class Config:
        from_attributes = True

# Categories
class CategoryIn(BaseModel):
    name: str
    # Pydantic v2 uses `pattern` instead of `regex`
    type: str = Field(pattern="^(income|expense)$")

class CategoryOut(BaseModel):
    id: int
    name: str
    type: str
    class Config:
        from_attributes = True

# Transactions
class TransactionIn(BaseModel):
    date: date
    amount: float
    description: Optional[str] = None
    category_id: Optional[int] = None

class TransactionOut(BaseModel):
    id: int
    date: date
    amount: float
    description: Optional[str]
    category_id: Optional[int]
    category_name: Optional[str]
    class Config:
        from_attributes = True

class PaginatedTransactions(BaseModel):
    items: List[TransactionOut]
    total: int
    page: int
    page_size: int

# Budgets
class BudgetIn(BaseModel):
    category_id: Optional[int] = None
    month: int = Field(ge=1, le=12)
    year: int
    amount: float

class BudgetOut(BaseModel):
    id: int
    category_id: Optional[int]
    month: int
    year: int
    amount: float
    class Config:
        from_attributes = True

# Reports
class SummaryOut(BaseModel):
    total_income: float
    total_expense: float
    net: float
    by_category: list[dict]
    trend: list[dict]
