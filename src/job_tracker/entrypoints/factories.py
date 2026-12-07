from pathlib import Path
from typing import Literal
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

from job_tracker.domain.protocols import VacancyRepository, ApplicationRepository, VacancyWriter, VacancyReader, UnitOfWork
from job_tracker.adapters.repositories import FixedSource, JsonFileSource, DatabaseVacancySource, DatabaseApplicationSource, VacancyDatabaseWriter, VacancyDatabaseReader
from job_tracker.adapters.uow import SqlAlchemyUnitOfWork
from job_tracker.domain.dispatcher import Dispatcher


load_dotenv()
engine = create_engine(os.getenv("DATABASE_URL"))
SessionLocal = sessionmaker(bind=engine)

def make_vacancy_source(config: Literal["json", "fixed", "db"], path: Path | None = None) -> VacancyRepository:
    """Фабирика Vacancy. Выбрать реализацию VacancySource по конфигурации"""
    match config:
        case "fixed":
            return FixedSource()
        case "json":
            if path is None:
                raise ValueError("для источника 'json' нужен путь к файлу")
            return JsonFileSource(path)
        case "db":
            return DatabaseVacancySource(SessionLocal())
        case _:
            raise ValueError("неизвестный источник")

def make_application_source() -> ApplicationRepository:
    session = SessionLocal()
    return DatabaseApplicationSource(session)

def make_source_vacancy_writer() -> VacancyWriter:
    session = SessionLocal()
    return VacancyDatabaseWriter(session)

def make_source_vacancy_reader() -> VacancyReader:
    session = SessionLocal()
    return VacancyDatabaseReader(session)

def make_uow(dispatcher: Dispatcher) -> UnitOfWork:
    return SqlAlchemyUnitOfWork(SessionLocal, dispatcher)