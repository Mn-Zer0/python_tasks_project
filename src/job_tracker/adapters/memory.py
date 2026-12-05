from job_tracker.domain.models import Application, ApplicationStatus

class InMemoryApplicationRepository:
    def __init__(self) -> None:
        self._data: dict[int, Application] = {}
        self._next_id: int = 1

    def get_by_id(self, vacancy_id: int) -> Application | None:
        return self._data.get(vacancy_id)

    def save(self, application: Application) -> None:
        if getattr(application, "id", 0) == 0:
            application.id = self._next_id
            self._next_id += 1
        self._data[application.vacancy_id] = application

    def fetch(self) -> list[Application]:
        return list(self._data.values())