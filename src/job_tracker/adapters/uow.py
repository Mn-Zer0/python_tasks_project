from sqlalchemy.orm import Session, sessionmaker
from job_tracker.adapters.repositories import DatabaseApplicationSource
from job_tracker.domain.protocols import ApplicationRepository, UnitOfWork


class SqlAlchemyUnitOfWork:
    def __init__(self, session_factory: sessionmaker[Session]) -> None:
        self._session_factory = session_factory
        self._session: Session | None = None
        self.applications: ApplicationRepository | None = None

    def __enter__(self) -> "SqlAlchemyUnitOfWork":
        self._session = self._session_factory()
        self.applications = DatabaseApplicationSource(self._session)
        return self

    def __exit__(self, *exc_info: object) -> None:
        if self._session:
            self._session.rollback()
            self._session.close()
        self._session = None
        self.applications = None

    def commit(self) -> None:
        if self._session:
            self._session.commit()

    def rollback(self) -> None:
        if self._session:
            self._session.rollback()