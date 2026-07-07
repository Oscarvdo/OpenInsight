class EventOrchestrator:
    """
    Centralized operational event state manager.

    Removes manual event flags from test_camera.py.
    """

    def __init__(self):

        self.active_events = {}

    def is_active(self, event_type):

        return self.active_events.get(
            event_type,
            False
        )

    def mark_active(self, event_type):

        self.active_events[event_type] = True

    def mark_inactive(self, event_type):

        self.active_events[event_type] = False