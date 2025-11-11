from fastapi import FastAPI, Path
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import math

app = FastAPI(title="Factorial Service", version="1.0.0")

class FactorialResponse(BaseModel):
    input: int
    factorial: int
    etiqueta: str  

def parity_of(n: int) -> str:
    return "par" if (n % 2 == 0) else "impar"

@app.get("/factorial/{n}", response_model=FactorialResponse)
def get_factorial(
    n: int = Path(..., ge=0, description="Número entero >= 0")
):
    fact = math.factorial(n)

    etiqueta = parity_of(n)

    return JSONResponse(
        content={
            "El número es": n,
            "Su factorial es": fact,
            "Y el número es": etiqueta
        }
    )

