

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

PRESSURE_TO_PA = {
    "pa": 1.0,
    "kpa": 1000.0,
    "bar": 100000.0,
    "psi": 6894.757,
}

class ConvertRequest(BaseModel):
    value: float
    from_unit: str
    to_unit: str

@app.post("/convert")
def convert_pressure(req: ConvertRequest):
    from_u = req.from_unit.strip().lower()
    to_u = req.to_unit.strip().lower()

    if from_u not in PRESSURE_TO_PA or to_u not in PRESSURE_TO_PA:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported unit. Use one of: {list(PRESSURE_TO_PA.keys())}",
        )

    value_in_pa = req.value * PRESSURE_TO_PA[from_u]
    result = value_in_pa / PRESSURE_TO_PA[to_u]

    return {
        "input": f"{req.value} {from_u}",
        "output": f"{result:.5f} {to_u}",
        "result": round(result, 5),
    }
    
