from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/calc")
def calc(a: float, b: float, op: str):
    if op == "+": return {"result": a + b}
    if op == "-": return {"result": a - b}
    if op == "*": return {"result": a * b}
    if op == "/":
        if b == 0:
            raise HTTPException(status_code=400, detail="0!")
        return {"result": a / b}
    raise HTTPException(status_code=400, detail="unknown operation")
