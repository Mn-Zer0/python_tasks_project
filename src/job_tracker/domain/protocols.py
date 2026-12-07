from typing import Protocol, Self
from job_tracker.domain.models import Vacancy, Application
from typing import Any, Protocol, Self


class VacancyRepository(Protocol):
    """Протокол получения вакансий
    Реализации возвращают готовые доменные объекты
    """

    def fetch(self) -> list[Vacancy]: ...

class VacancyWriter(Protocol):
    """Протокол записи вакансий в базу данных"""
    def add(self, vacancy: Vacancy) -> bool: ...

class VacancyReader(Protocol):
    """Протокол сортировки (в будущем может заменить или стать частью VacancySource)"""
    def fetch(
            self,
            status: str | None = None,
            sort_by: str = "id",
            order: str = "asc",
            limit: int = 10,
            offset: int = 0
    ) -> list[Vacancy]: ...

class ApplicationRepository(Protocol):
    """Протокол для Application"""
    def get_by_id(self, vacancy_id: int) -> Application: ...
    def save(self, application: Application) -> None: ...
    def fetch(self) -> list[Application]: ...

class UnitOfWork(Protocol):
    applications: ApplicationRepository | None
    def __enter__(self) -> Self: ...
    def __exit__(self, *args: object) -> None: ...
    def commit(self) -> None: ...
    def rollback(self) -> None: ...
    def track(self, entity: Any) -> None: ...