from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class CalculationCreate(BaseModel):
    operation: str
    operand1: float
    operand2: float

class CalculationUpdate(BaseModel):
    operation: Optional[str] = None
    operand1: Optional[float] = None
    operand2: Optional[float] = None

class CalculationResponse(BaseModel):
    id: int
    operation: str
    operand1: float
    operand2: float
    result: float
    user_id: Optional[int] = None
    created_at: datetime

    class Config:
        from_attributes = True
