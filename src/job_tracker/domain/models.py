from dataclasses import dataclass, field
from enum import StrEnum
from job_tracker.domain.exceptions import DomainError, TransitionError
from job_tracker.domain.events import ApplicationStatusChanged


class Status(StrEnum):
    """Статус вакансии"""

    OPEN = "open"
    CLOSED = "closed"


class ApplicationStatus(StrEnum):
    """Статус вашей заявки на вакансию."""

    SAVED = "saved"
    APPLIED = "applied"
    INTERVIEW = "interview"
    OFFER = "offer"
    REJECTED = "rejected"


@dataclass
class Vacancy:
    """Вакансия - доменная сущность"""

    id: int
    title: str
    salary: int
    status: Status

    def close(self) -> None:
        """Перевести вакансию в статус CLOSED"""
        if self.status is Status.CLOSED:
            raise DomainError("Вакансия уже закрыта")
        self.status = Status.CLOSED

    def open(self) -> None:
        """Перевести вакансию в статус OPEN"""
        if self.status is Status.OPEN:
            raise DomainError("Вакансия уже открыта")
        self.status = Status.OPEN


@dataclass
class Application:
    id: int
    vacancy_id: int
    status: ApplicationStatus = ApplicationStatus.SAVED

    _events: list[ApplicationStatusChanged] = field(default_factory=list, init=False, repr=False)

    def move_to(self, new: ApplicationStatus) -> None:
        if new == self.status:
            return
        if new not in ALLOWED[self.status]:
            raise TransitionError(
                f"нельзя перейти из {self.status} в {new}; "
                f"из {self.status} разрешено: {ALLOWED[self.status]}"
            )

        old_status = self.status
        self.status = new
        self._events.append(ApplicationStatusChanged(self.id, old_status, new))

    def pull_events(self) -> list[ApplicationStatusChanged]:
        """Забрать накопленные события и очистить список."""
        events = self._events[:]
        self._events.clear()
        return events


ALLOWED: dict[ApplicationStatus, frozenset[ApplicationStatus]] = {
    ApplicationStatus.SAVED: frozenset({ApplicationStatus.APPLIED}),
    ApplicationStatus.APPLIED: frozenset({ApplicationStatus.INTERVIEW, ApplicationStatus.REJECTED}),
    ApplicationStatus.INTERVIEW: frozenset({ApplicationStatus.OFFER, ApplicationStatus.REJECTED}),
    ApplicationStatus.REJECTED: frozenset({}),
    ApplicationStatus.OFFER: frozenset({}),
}