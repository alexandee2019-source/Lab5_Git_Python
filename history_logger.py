class HistoryLogger:
    def __init__(self):
        self._logs = []

    def log(self, entry):
        self._logs.append(entry)

    def get_history(self):
        return self._logs