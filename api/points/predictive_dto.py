from typing import Annotated

from fastapi import HTTPException

from pydantic import BaseModel, validator
from datetime import date, timedelta, datetime


class ForecastPointsListRequest(BaseModel):
    date: Annotated[str, "Date in YYYY-MM-DD format"]

    @validator("date")
    def validate_date(cls, value):
        _date = datetime.strptime(value, "%Y-%m-%d").date()
        today = date.today()
        max_date = today + timedelta(days=7)

        if _date < today:
            raise HTTPException(
                status_code=400, detail="Date must be today or in the future"
            )

        if _date > max_date:
            raise HTTPException(status_code=400, detail="Date is too far in the future")

        return value


class ForecastPointRequest(BaseModel):
    point_id: Annotated[str, "ID of the point"]
    date: Annotated[str, "Date in YYYY-MM-DD format"]

    @validator("date")
    def validate_date(cls, value):
        _date = datetime.strptime(value, "%Y-%m-%d").date()
        today = date.today()
        max_date = today + timedelta(days=7)

        if _date <= today:
            raise ValueError("invalid_date__past")

        if _date > max_date:
            raise ValueError("invalid_date__too_far")

        return value
