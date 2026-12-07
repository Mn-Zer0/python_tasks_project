from typing import Any
from sqlalchemy.orm import Session, sessionmaker
from job_tracker.adapters.repositories import DatabaseApplicationSource
from job_tracker.domain.dispatcher import Dispatcher
from job_tracker.domain.protocols import ApplicationRepository, UnitOfWork


class SqlAlchemyUnitOfWork:
    def __init__(self, session_factory: sessionmaker[Session], dispatcher: Dispatcher) -> None:
        self._session_factory = session_factory
        self._dispatcher = dispatcher
        self._session: Session | None = None
        self.applications: ApplicationRepository | None = None
        self._tracked_entities: list[Any] = []

    def track(self, entity: Any) -> None:
        self._tracked_entities.append(entity)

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
        self._tracked_entities.clear()

    def commit(self) -> None:
        if not self._session:
            return
        self._session.commit()

        for entity in self._tracked_entities:
            for event in entity.pull_events():
                self._dispatcher.publish(event)
        self._tracked_entities.clear()

    def rollback(self) -> None:
        """Откатить текущую транзакцию (для явного вызова из сервиса/теста)"""
        if self._session:
            self._session.rollback()