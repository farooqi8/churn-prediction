from fastapi import APIRouter
from api.schemas import CustomerInput, PredictionOutput
from predict import predict_churn

router = APIRouter()

@router.post("/predict", response_model=PredictionOutput)
def predict(customer: CustomerInput):
    customer_dict = customer.model_dump()
    result = predict_churn(customer_dict)
    return result