from pathlib import Path
from typing import Literal

from job_tracker.domain.protocols import VacancyRepository, ApplicationRepository, VacancyWriter, VacancyReader
from job_tracker.adapters.repositories import FixedSource, JsonFileSource, DatabaseVacancySource, DatabaseApplicationSource, VacancyDatabaseWriter, VacancyDatabaseReader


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
            return DatabaseVacancySource()
        case _:
            raise ValueError("неизвестный источник")

def make_application_source() -> ApplicationRepository:
    return DatabaseApplicationSource()

def make_source_vacancy_writer() -> VacancyWriter:
    return VacancyDatabaseWriter()

def make_source_vacancy_reader() -> VacancyReader:
    return VacancyDatabaseReader()