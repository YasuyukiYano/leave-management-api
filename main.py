from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_session
from services.leave_service import create_leave_request, get_leave_request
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


@app.get(
    "/leave-requests/{request_id}",
    response_model=LeaveRequestResponse,
)
def get_leave_request_endpoint(
    request_id: int,
    session: Session = Depends(get_session),
):
    leave_request = get_leave_request(
        session=session,
        request_id=request_id,
    )

    if leave_request is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="休暇申請が見つかりません",
        )

    return leave_request