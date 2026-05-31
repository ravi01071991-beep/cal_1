from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi import Request
from pydantic import BaseModel

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

# Memory Storage (RAM)
history = []


class Calculation(BaseModel):
    num1: float
    num2: float
    operation: str


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


@app.post("/calculate")
async def calculate(data: Calculation):

    if data.operation == "+":
        result = data.num1 + data.num2

    elif data.operation == "-":
        result = data.num1 - data.num2

    elif data.operation == "*":
        result = data.num1 * data.num2

    elif data.operation == "/":
        if data.num2 == 0:
            return {"error": "Cannot divide by zero"}

        result = data.num1 / data.num2

    else:
        return {"error": "Invalid operation"}

    record = {
        "expression": f"{data.num1} {data.operation} {data.num2}",
        "result": result
    }

    history.append(record)

    return {
        "result": result,
        "history": history
    }


@app.get("/history")
async def get_history():
    return history