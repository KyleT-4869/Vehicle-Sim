from enum import Enum

class MovementState(Enum):
    AT_REST = 1
    KEY_MOVEMENT = 2
    CLICK_MOVEMENT = 3
    QUEUE_MOVEMENT = 4
    RETRACE_MOVEMENT = 5

class State:
    def __init__(self):
        self._current_state = MovementState.AT_REST

    def set_AT_REST(self):
        self._current_state = MovementState.AT_REST

    def set_KEY_MOVEMENT(self):
        self._current_state = MovementState.KEY_MOVEMENT

    def set_CLICK_MOVEMENT(self):
        self._current_state = MovementState.CLICK_MOVEMENT

    def set_QUEUE_MOVEMENT(self):
        self._current_state = MovementState.QUEUE_MOVEMENT

    def set_RETRACE_MOVEMENT(self):
        self._current_state = MovementState.RETRACE_MOVEMENT

    def is_AT_REST(self):
        return self._current_state == MovementState.AT_REST

    def is_KEY_MOVEMENT(self):
        return self._current_state == MovementState.KEY_MOVEMENT

    def is_CLICK_MOVEMENT(self):
        return self._current_state == MovementState.CLICK_MOVEMENT

    def is_QUEUE_MOVEMENT(self):
        return self._current_state == MovementState.QUEUE_MOVEMENT

    def is_RETRACE_MOVEMENT(self):
        return self._current_state == MovementState.RETRACE_MOVEMENT