from datetime import date

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from orm_models import Base, Employee, LeaveRequest
from schemas import LeaveRequestCreate
from services.leave_service import create_leave_request


def test_create_leave_request():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)

    with Session(engine) as session:
        employee = Employee(
            employee_code="EMP001",
            name="田中",
            department="人事部",
        )
        session.add(employee)
        session.commit()
        session.refresh(employee)

        assert employee.id == 1

        leave_request_create = LeaveRequestCreate(
            employee_id=employee.id,
            start_date=date(2026, 12, 21),
            end_date=date(2026, 12, 22),
            leave_type="paid_leave",
            reason="私用",
        )

        created_request = create_leave_request(
            session=session,
            leave_request_create=leave_request_create,
        )

        assert created_request.id == 1
        assert created_request.employee_id == employee.id
        assert created_request.status == "pending"

        saved_request = session.get(LeaveRequest, created_request.id)

        assert saved_request is not None
        assert saved_request.reason == "私用"

        employee_id = employee.id
        request_id = created_request.id

    with Session(engine) as new_session:
        saved_request = new_session.get(LeaveRequest, request_id)

        assert saved_request is not None
        assert saved_request.employee_id == employee_id
        assert saved_request.reason == "私用"