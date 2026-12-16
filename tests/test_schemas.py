import pytest
from datetime import date
from pydantic import ValidationError
from schemas import LeaveRequestCreate, LeaveRequestResponse
from orm_models import LeaveRequest


def test_create_leave_request_with_valid_dates():
    leave_request = LeaveRequestCreate(
        employee_id=1,
        start_date=date(2026, 12, 20),
        end_date=date(2026, 12, 22),
        leave_type="paid_leave",
    )

    assert leave_request.start_date == date(2026, 12, 20)
    assert leave_request.end_date == date(2026, 12, 22)


def test_create_leave_request_with_invalid_dates():
    with pytest.raises(ValidationError):
        LeaveRequestCreate(
            employee_id=1,
            start_date=date(2026, 12, 22),
            end_date=date(2026, 12, 20),
            leave_type="paid_leave",
        )


def test_leave_request_response_from_orm():
    leave_request = LeaveRequest(
        id=1,
        employee_id=1,
        start_date=date(2026, 12, 20),
        end_date=date(2026, 12, 20),
        leave_type="paid_leave",
        reason=None,
        status="pending",
    )
    response = LeaveRequestResponse.model_validate(leave_request)
    assert response.id == 1
    assert response.employee_id == 1
    assert response.status == "pending"