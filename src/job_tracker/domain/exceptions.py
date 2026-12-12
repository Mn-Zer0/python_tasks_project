class DomainError(Exception):
    """Кастомный Exception"""

    pass


class TransitionError(Exception):
    """Переход между этими состояниями запрещён правилами домена"""

    pass


class SourceError(Exception):
    """Источник не смог отдать данные"""

    pass
