from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.schemas.calculation import CalculationCreate, CalculationUpdate, CalculationResponse
from app.models.calculation import Calculation
from typing import List

router = APIRouter(prefix="/calculations", tags=["calculations"])

def perform_calculation(operation: str, operand1: float, operand2: float) -> float:
    if operation == "add":
        return operand1 + operand2
    elif operation == "subtract":
        return operand1 - operand2
    elif operation == "multiply":
        return operand1 * operand2
    elif operation == "divide":
        if operand2 == 0:
            raise HTTPException(status_code=400, detail="Cannot divide by zero")
        return operand1 / operand2
    else:
        raise HTTPException(status_code=400, detail="Invalid operation")

@router.get("", response_model=List[CalculationResponse])
def browse_calculations(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    calculations = db.query(Calculation).offset(skip).limit(limit).all()
    return calculations

@router.get("/{calculation_id}", response_model=CalculationResponse)
def read_calculation(calculation_id: int, db: Session = Depends(get_db)):
    calculation = db.query(Calculation).filter(Calculation.id == calculation_id).first()
    if not calculation:
        raise HTTPException(status_code=404, detail="Calculation not found")
    return calculation

@router.post("", response_model=CalculationResponse, status_code=status.HTTP_201_CREATED)
def add_calculation(calc: CalculationCreate, db: Session = Depends(get_db)):
    result = perform_calculation(calc.operation, calc.operand1, calc.operand2)
    new_calc = Calculation(
        operation=calc.operation,
        operand1=calc.operand1,
        operand2=calc.operand2,
        result=result
    )
    db.add(new_calc)
    db.commit()
    db.refresh(new_calc)
    return new_calc

@router.put("/{calculation_id}", response_model=CalculationResponse)
def edit_calculation(calculation_id: int, calc: CalculationUpdate, db: Session = Depends(get_db)):
    db_calc = db.query(Calculation).filter(Calculation.id == calculation_id).first()
    if not db_calc:
        raise HTTPException(status_code=404, detail="Calculation not found")
    
    update_data = calc.model_dump(exclude_unset=True)
    
    for key, value in update_data.items():
        setattr(db_calc, key, value)
    
    # Recalculate result
    db_calc.result = perform_calculation(db_calc.operation, db_calc.operand1, db_calc.operand2)
    
    db.commit()
    db.refresh(db_calc)
    return db_calc

@router.delete("/{calculation_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_calculation(calculation_id: int, db: Session = Depends(get_db)):
    db_calc = db.query(Calculation).filter(Calculation.id == calculation_id).first()
    if not db_calc:
        raise HTTPException(status_code=404, detail="Calculation not found")
    
    db.delete(db_calc)
    db.commit()
    return None
