import logging
from job_tracker.domain.events import ApplicationStatusChanged

logger = logging.getLogger(__name__)

def log_handler(event: ApplicationStatusChanged) -> None:
    """Первый обработчик: пишет в журнал"""
    logger.info(
        f"Отклик {event.application_id}: статус изменён с {event.old_status} на {event.new_status}"
    )

class FakeNotifier:
    """Второй обработчик: имитация отправки уведомления"""
    def __init__(self) -> None:
        self.messages: list[str] = []

    def notify(self, event: ApplicationStatusChanged) -> None:
        self.messages.append(
            f"Уведомление: отклик {event.application_id} теперь {event.new_status}"
        )