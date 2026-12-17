from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session

from database import get_session
from services.leave_service import create_leave_request
from schemas import LeaveRequestCreate, LeaveRequestResponse

app = FastAPI()


@app.post(
    "/leave-requests",
    response_model=LeaveRequestResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_leave_request_endpoint(
    leave_request_create: LeaveRequestCreate,
    session: Session = Depends(get_session),
):
    created_request = create_leave_request(
        session=session,
        leave_request_create=leave_request_create,
    )

    return created_request