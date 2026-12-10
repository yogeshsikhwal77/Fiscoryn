"""Version 1 API router."""

from decimal import Decimal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field

router = APIRouter(prefix="/api/v1")


class SampleRequest(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    description: str = Field(min_length=1, max_length=255)
    amount: Decimal = Field(gt=0, max_digits=14, decimal_places=2)


@router.post(
    "/sample",
    response_model=SampleRequest,
    tags=["Sample"],
    summary="Validate sample financial data",
)
def validate_sample(data: SampleRequest) -> SampleRequest:
    return data
