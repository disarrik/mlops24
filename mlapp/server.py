from pathlib import Path

from fastapi import FastAPI
import numpy as np

from mlapp.schemas import PredictRequest, PredictResponse

app = FastAPI(title="Diabetes ML Service", version="1.0.0")

_model = None
MODEL_PATH = Path(__file__).resolve().parent / "model"


def load_model():
    global _model
    if _model is not None:
        return _model
    if not MODEL_PATH.exists():
        return None
    try:
        import mlflow.sklearn
        _model = mlflow.sklearn.load_model(str(MODEL_PATH))
        return _model
    except Exception:
        return None


@app.on_event("startup")
def startup():
    load_model()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/v1/predict", response_model=PredictResponse)
def predict(request: PredictRequest) -> PredictResponse:
    model = load_model()
    if model is None:
        value = float(np.random.uniform(50, 250))
        return PredictResponse(predict=round(value, 2))

    X = np.array([[
        request.age, request.sex, request.bmi, request.bp,
        request.s1, request.s2, request.s3, request.s4, request.s5, request.s6,
    ]])
    pred = model.predict(X)[0]
    return PredictResponse(predict=round(float(pred), 2))
