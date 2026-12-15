from datetime import date, datetime
from sqlalchemy import ForeignKey
from sqlalchemy.orm import(
    DeclarativeBase, Mapped, mapped_column, relationship
)

class Base(DeclarativeBase):
    pass


class Employee(Base):
    __tablename__ = "employees"

    id: Mapped[int] = mapped_column(primary_key=True)
    employee_code: Mapped[str] = mapped_column(unique=True)
    name: Mapped[str] = mapped_column()
    department: Mapped[str] = mapped_column()

    leave_requests: Mapped[list["LeaveRequest"]] = relationship(
        foreign_keys="LeaveRequest.employee_id",
        back_populates="employee",
    )


class LeaveRequest(Base):
    __tablename__ = "leave_requests"

    id: Mapped[int] = mapped_column(primary_key=True)

    employee_id: Mapped[int] = mapped_column(
        ForeignKey("employees.id"),
    )

    reviewer_id: Mapped[int | None] = mapped_column(
        ForeignKey("employees.id"),
    )

    # 申請日時
    requested_at: Mapped[datetime] = mapped_column(
        default=datetime.now,
    )

    start_date: Mapped[date] = mapped_column()

    end_date: Mapped[date] = mapped_column()

    status: Mapped[str] = mapped_column(
        default="pending",
    )

    reason: Mapped[str | None] = mapped_column()

    leave_type: Mapped[str] = mapped_column()

    employee: Mapped["Employee"] = relationship(
        foreign_keys=[employee_id],
        back_populates="leave_requests",
    )

    reviewer: Mapped["Employee | None"] = relationship(
        foreign_keys=[reviewer_id],
    )