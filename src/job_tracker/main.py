import sys
from pathlib import Path

from job_tracker.adapters.mappers import filter_records, is_rule
from job_tracker.domain.models import Application, ApplicationStatus
from job_tracker.domain.protocols import VacancyRepository
from job_tracker.domain.exceptions import SourceError
from job_tracker.entrypoints.factories import make_vacancy_source

file = Path(__file__).parent / "task.json"


def main() -> None:
    source: VacancyRepository = make_vacancy_source("db")

    try:
        vacancies = source.fetch()
    except SourceError as e:
        print(e)
        sys.exit(1)

    filtered = filter_records(vacancies, is_rule, key="status", value="open", limit=10)

    if filtered:
        for vacancy in filtered:
            print(vacancy.id, vacancy.title, vacancy.salary, vacancy.status)
    else:
        print("Записи не найдены")

    app = Application(id=1, vacancy_id=1)
    app.move_to(ApplicationStatus.APPLIED)


if __name__ == "__main__":
    main()
