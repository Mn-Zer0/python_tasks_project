from job_tracker.domain.protocols import ApplicationRepository
from job_tracker.domain.models import Application, ApplicationStatus


def change_application_status(
        repo: ApplicationRepository,
        vacancy_id: int,
        new_status: ApplicationStatus
) -> Application:
    """Сценарий изменения статуса отклика на вакансию.

    Если отклика еще нет, он создается со статусом SAVED,
    после чего переводится в новый статус.
    """
    app = repo.get_by_id(vacancy_id)

    if app is None:
        app = Application(id=0, vacancy_id=vacancy_id)

    app.move_to(new_status)
    repo.save(app)
    return app