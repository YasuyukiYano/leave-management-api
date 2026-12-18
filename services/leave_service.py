from sqlalchemy.orm import Session

from orm_models import LeaveRequest
from schemas import LeaveRequestCreate


# Pydanticで検証された申請データからSQLAlchemyのORMオブジェクトを作成
def create_leave_request(
    session: Session,
    leave_request_create: LeaveRequestCreate,
) -> LeaveRequest:
    # Pydanticモデルを辞書に変換する
    data = leave_request_create.model_dump()

    # dataをアンパッキングしてORMオブジェクトを生成
    leave_request = LeaveRequest(**data)

    session.add(leave_request)
    session.commit()
    session.refresh(leave_request)

    return leave_request


def get_leave_request(
    session: Session,
    request_id: int,
) -> LeaveRequest | None:
    return session.get(LeaveRequest, request_id)