from dataclasses import dataclass
from job_tracker.domain.models import ApplicationStatus

@dataclass(frozen=True)
class ApplicationStatusChanged:
    """Событие: статус отклика был изменён."""
    application_id: int
    old_status: ApplicationStatus
    new_status: ApplicationStatus