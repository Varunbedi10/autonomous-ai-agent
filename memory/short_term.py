# memory/short_term.py

class ShortTermMemory:
    def __init__(self):
        self.events = []

    def add_event(self, event: dict):
        self.events.append(event)

    def get_events(self):
        return self.events
