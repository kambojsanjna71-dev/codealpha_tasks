from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from app.predict import predict_credit_risk

app = FastAPI(title="Credit Scoring API")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


class CreditRequest(BaseModel):
    Age: int
    Sex: str
    Job: int
    Housing: str
    SavingAccounts: str
    CheckingAccount: str
    CreditAmount: float
    Duration: int
    Purpose: str


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        name="index.html",
        context={"request": request}
    )


@app.post("/predict")
async def predict(data: CreditRequest):

    input_data = {
        "Age": data.Age,
        "Sex": data.Sex,
        "Job": data.Job,
        "Housing": data.Housing,
        "Saving accounts": data.SavingAccounts,
        "Checking account": data.CheckingAccount,
        "Credit amount": data.CreditAmount,
        "Duration": data.Duration,
        "Purpose": data.Purpose
    }

    prediction = predict_credit_risk(input_data)

    return {"prediction": prediction}