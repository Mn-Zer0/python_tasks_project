from collections import defaultdict
from typing import Any, Callable

class Dispatcher:
    def __init__(self) -> None:
        self._handlers: dict[type, list[Callable[[Any], None]]] = defaultdict(list)

    def subscribe(self, event_type: type, handler: Callable[[Any], None]) -> None:
        """Подписать обработчик на событие"""
        self._handlers[event_type].append(handler)

    def publish(self, event: object) -> None:
        """Вызвать все обработчики для этого события"""
        for handler in self._handlers[type(event)]:
            handler(event)