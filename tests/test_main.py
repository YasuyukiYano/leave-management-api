from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from main import app
from database import get_session
from orm_models import Base, Employee, LeaveRequest

client = TestClient(app)

test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
Base.metadata.create_all(bind=test_engine)


def get_test_session():
    with Session(test_engine) as session:
        yield session


def test_create_leave_request_endpoint():
    with Session(test_engine) as session:
        employee = Employee(
            employee_code="EMP002",
            name="佐藤",
            department="総務部",
        )
        session.add(employee)
        session.commit()
        session.refresh(employee)
        employee_id = employee.id

    data = {
        "employee_id": employee_id,
        "start_date": "2026-12-21",
        "end_date": "2026-12-22",
        "leave_type": "paid_leave",
        "reason": "私用",
    }

    response = client.post("/leave-requests", json=data)

    assert response.status_code == 201, response.text

    response_data = response.json()

    assert response_data["employee_id"] == employee_id
    assert response_data["leave_type"] == "paid_leave"
    assert response_data["status"] == "pending"