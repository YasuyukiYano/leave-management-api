from datetime import date

from pydantic import BaseModel, ConfigDict, Field, model_validator


class LeaveRequestCreate(BaseModel):
    employee_id: int = Field(ge=1)
    start_date: date
    end_date: date
    leave_type: str
    reason: str | None = None

    @model_validator(mode="after")
    def validate_date_range(self):
        if self.start_date > self.end_date:
            raise ValueError("終了日は開始日以降にしてください")

        return self


class LeaveRequestResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    employee_id: int
    start_date: date
    end_date: date
    leave_type: str
    reason: str | None
    status: str