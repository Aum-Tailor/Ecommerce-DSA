
from datetime import datetime
from data_structures.circular_queue import CircularQueue


class ActivityLogs:
    def __init__(self, capacity=100):
        self.logs = CircularQueue(capacity)

    def log_activity(self, action, details):
        log = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "action": action,
            "details": details
        }

        if self.logs.is_full():
            self.logs.dequeue()

        self.logs.enqueue(log)

        return True

    def get_all_logs(self):
        return self.logs.display()

    def get_latest_log(self):
        all_logs = self.logs.display()

        if not all_logs:
            return None

        return all_logs[-1]

    def get_log_count(self):
        return self.logs.get_size()

    def clear_logs(self):
        self.logs = CircularQueue(self.logs.capacity)
