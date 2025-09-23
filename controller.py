class Controller:
    def __init__(self):
        self._request_count = 0

    def process_message(self, message: str) -> str:
        """Обрабатывает сообщение и возвращает ответ"""
        self._request_count += 1
        return f"Эхо: {message}"

    def get_stats(self) -> str:
        """Возвращает статистику обращений"""
        return f"Количество обращений: {self._request_count}"

    @property
    def request_count(self) -> int:
        return self._request_count