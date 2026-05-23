# Log Storage Module

import json
from datetime import datetime

class LogStorage:
    def __init__(self, filename='conversations.log'):
        self.filename = filename
        self.logs = self._load_logs()

    def _load_logs(self):
        try:
            with open(self.filename, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def save_log(self, log_entry):
        self.logs.append(log_entry)
        with open(self.filename, 'w') as f:
            json.dump(self.logs, f, indent=2)

    def get_logs(self, limit=100):
        return self.logs[-limit:]