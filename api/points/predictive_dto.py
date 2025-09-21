from turtle import pd
from typing import Annotated
from enum import Enum
from pydantic import BaseModel, field_validator
from datetime import date, timedelta
from datetime import datetime, date

class ForecastPointRequest(BaseModel): 
    point_id: Annotated[str, "ID of the point"]
    date: Annotated[str, "Date in YYYY-MM-DD format"]

    @field_validator("date")
    def validate_date(cls, value):

        _date = datetime.strptime(value, "%Y-%m-%d").date()
        today = date.today()
        max_date = today + timedelta(days=7)

        if _date <= today:
            raise ValueError("invalid_date__past")

        if _date > max_date:
            raise ValueError("invalid_date__too_far")

        return value
        
