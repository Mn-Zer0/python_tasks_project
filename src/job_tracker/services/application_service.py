from job_tracker.domain.protocols import UnitOfWork
from job_tracker.domain.models import Application, ApplicationStatus


def change_application_status(
        uow: UnitOfWork,
        vacancy_id: int,
        new_status: ApplicationStatus
) -> Application:
    with uow:
        assert uow.applications is not None
        app = uow.applications.get_by_id(vacancy_id)

        if app is None:
            app = Application(id=0, vacancy_id=vacancy_id)

        app.move_to(new_status)
        uow.applications.save(app)

        uow.track(app)
        uow.commit()

        return app