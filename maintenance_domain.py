from dataclasses import dataclass
from datetime import date, timedelta
from enum import Enum


class WorkOrderStatus(str, Enum):
    OPEN = "OPEN"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


ALLOWED_TRANSITIONS = {
    WorkOrderStatus.OPEN: {WorkOrderStatus.IN_PROGRESS, WorkOrderStatus.CANCELLED},
    WorkOrderStatus.IN_PROGRESS: {WorkOrderStatus.COMPLETED, WorkOrderStatus.CANCELLED},
    WorkOrderStatus.COMPLETED: set(),
    WorkOrderStatus.CANCELLED: set(),
}


@dataclass(frozen=True)
class MaintenanceAsset:
    code: str
    interval_days: int
    last_service_date: date

    def next_due_date(self) -> date:
        return self.last_service_date + timedelta(days=self.interval_days)

    def is_overdue(self, today: date) -> bool:
        return today > self.next_due_date()


def transition_status(current: WorkOrderStatus, target: WorkOrderStatus) -> WorkOrderStatus:
    if target not in ALLOWED_TRANSITIONS[current]:
        raise ValueError(f"Invalid work order transition: {current.value} -> {target.value}")
    return target
