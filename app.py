from pathlib import Path
from typing import Literal
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

ARTIFACT = Path(__file__).parent / 'artifacts' / 'loan_default_model.joblib'
BUNDLE = joblib.load(ARTIFACT)
MODEL = BUNDLE['model']
FEATURES = BUNDLE['features']
MODEL_VERSION = BUNDLE['version']

app = FastAPI(title='Loan Default Scoring API', version='1.0.0')
app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_methods=['GET', 'POST'], allow_headers=['*'])
WEB_ROOT = Path(__file__).parent / 'web'
if WEB_ROOT.exists():
    app.mount('/assets', StaticFiles(directory=WEB_ROOT / 'assets'), name='assets')

@app.get('/', include_in_schema=False)
def index():
    if WEB_ROOT.exists():
        return FileResponse(WEB_ROOT / 'index.html')
    return {'service': 'loan-default-model', 'message': 'Web bundle not installed; use /docs for the API.'}

@app.get('/health')
def health():
    return {'status': 'ok', 'model': BUNDLE['model_name'], 'version': MODEL_VERSION}

@app.get('/{path:path}', include_in_schema=False)
def spa_fallback(path: str):
    root = WEB_ROOT.resolve()
    requested = (root / path).resolve()

    if not requested.is_relative_to(root):
        raise HTTPException(
            status_code=403,
            detail='Forbidden'
        )

    if root.exists() and requested.is_file():
        return FileResponse(requested)

    if root.exists():
        return FileResponse(root / 'index.html')

    raise HTTPException(
        status_code=404,
        detail='Not found'
    )

class LoanApplication(BaseModel):
    BusinessAge: float = Field(..., ge=0, le=200)
    AnnualRevenue: float = Field(..., ge=0)
    Employees: int = Field(..., ge=1, le=1_000_000)
    IndustrySector: Literal['Retail', 'Services', 'Manufacturing', 'Tech']
    CreditScore: int = Field(..., ge=300, le=850)
    MissedPaymentsLastYear: int = Field(..., ge=0, le=24)
    OwnerExperience: float = Field(..., ge=0, le=100)
    RequestedLoanAmount: float = Field(..., ge=0)

@app.post('/predict')
def predict(application: LoanApplication):
    try:
        row = pd.DataFrame([{key: getattr(application, key) for key in FEATURES}])
        probability = float(MODEL.predict_proba(row)[0, 1])
        prediction = int(probability >= 0.5)
        return {
            'decision': 'DEFAULT RISK' if prediction else 'LOWER RISK',
            'defaulted': prediction,
            'default_probability': round(probability, 4),
            'model': BUNDLE['model_name'],
            'model_version': MODEL_VERSION,
            'threshold': 0.5,
            'disclaimer': 'Screening estimate only; not a credit approval or denial.'
        }
    except Exception as exc:
        raise HTTPException(status_code=422, detail=f'Unable to score application: {exc}') from exc
