from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI(title="Math Operations API", version="1.0.0")


class CalculationRequest(BaseModel):
    a: float
    b: float
    operation: Literal["add", "subtract", "multiply", "divide"]


class CalculationResponse(BaseModel):
    a: float
    b: float
    operation: str
    result: float


@app.post("/calculate", response_model=CalculationResponse)
def calculate(request: CalculationRequest) -> CalculationResponse:
    """Perform a basic arithmetic operation on two numbers."""
    if request.operation == "add":
        result = request.a + request.b
    elif request.operation == "subtract":
        result = request.a - request.b
    elif request.operation == "multiply":
        result = request.a * request.b
    else:
        if request.b == 0:
            raise HTTPException(
                status_code=400,
                detail="Division by zero is not allowed.",
            )
        result = request.a / request.b

    return CalculationResponse(
        a=request.a,
        b=request.b,
        operation=request.operation,
        result=result,
    )
