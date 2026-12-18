import pytest
from datetime import date
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from database import get_session
from main import app
from orm_models import Base, Employee, LeaveRequest


client = TestClient(app)


@pytest.fixture
def test_engine():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(bind=engine)

    yield engine

    engine.dispose()


def get_test_session(test_engine):
    with Session(test_engine) as session:
        yield session


def test_create_leave_request_endpoint(test_engine):
    def override_get_session():
        yield from get_test_session(test_engine)

    app.dependency_overrides[get_session] = override_get_session

    try:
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

    finally:
        app.dependency_overrides.clear()


def test_get_leave_request_endpoint(test_engine):
    def override_get_session():
        yield from get_test_session(test_engine)

    app.dependency_overrides[get_session] = override_get_session

    try:
        with Session(test_engine) as session:
            employee = Employee(
                employee_code="EMP003",
                name="鈴木",
                department="営業部",
            )
            session.add(employee)
            session.commit()
            session.refresh(employee)

            leave_request = LeaveRequest(
                employee_id=employee.id,
                start_date=date(2026, 12, 21),
                end_date=date(2026, 12, 22),
                leave_type="paid_leave",
                reason="私用",
            )
            session.add(leave_request)
            session.commit()
            session.refresh(leave_request)
            request_id = leave_request.id

        response = client.get(f"/leave-requests/{request_id}")

        assert response.status_code == 200, response.text

        response_data = response.json()

        assert response_data["id"] == request_id
        assert response_data["leave_type"] == "paid_leave"
        assert response_data["reason"] == "私用"

    finally:
        app.dependency_overrides.clear()


def test_get_leave_request_not_found(test_engine):
    def override_get_session():
        yield from get_test_session(test_engine)

    app.dependency_overrides[get_session] = override_get_session

    try:
        response = client.get("/leave-requests/999999")

        assert response.status_code == 404, response.text
        assert response.json()["detail"] == "休暇申請が見つかりません"

    finally:
        app.dependency_overrides.clear()