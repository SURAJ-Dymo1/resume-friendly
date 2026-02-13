from pydantic import BaseModel, Field

class PredictionRequest(BaseModel):
    transaction_amount: float = Field(..., gt=0)
    transaction_hour: int = Field(..., ge=0, le=23)

class PredictionResponse(BaseModel):
    is_fraud: int
    confidence: float
