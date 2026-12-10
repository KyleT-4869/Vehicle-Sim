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
        self._previous_state = MovementState.AT_REST

    def set_AT_REST(self):
        if self.is_AT_REST():
            return
        else:
            self._previous_state = self._current_state
            self._current_state = MovementState.AT_REST

    def set_KEY_MOVEMENT(self):
        if self.is_KEY_MOVEMENT():
            return
        else:
            self._previous_state = self._current_state
            self._current_state = MovementState.KEY_MOVEMENT


    def set_CLICK_MOVEMENT(self):
        if self.is_CLICK_MOVEMENT():
            return
        else:
            self._previous_state = self._current_state
            self._current_state = MovementState.CLICK_MOVEMENT

    def set_QUEUE_MOVEMENT(self):
        if self.is_QUEUE_MOVEMENT():
            return
        else:
            self._previous_state = self._current_state
            self._current_state = MovementState.QUEUE_MOVEMENT

    def set_RETRACE_MOVEMENT(self):
        if self.is_RETRACE_MOVEMENT():
            return
        else:
            self._previous_state = self._current_state
            self._current_state = MovementState.RETRACE_MOVEMENT

    def get_current_state(self):
        return self._current_state

    def get_previous_state(self):
        return self._previous_state

    def is_AT_REST(self, previous=False):
        if not previous:
            return self._current_state == MovementState.AT_REST
        else:
            return self._previous_state == MovementState.AT_REST

    def is_KEY_MOVEMENT(self, previous=False):
        if not previous:
            return self._current_state == MovementState.KEY_MOVEMENT
        else:
            return self._previous_state == MovementState.KEY_MOVEMENT
        
    def is_CLICK_MOVEMENT(self, previous=False):
        if not previous:
            return self._current_state == MovementState.CLICK_MOVEMENT
        else:
            return self._previous_state == MovementState.CLICK_MOVEMENT
        
    def is_QUEUE_MOVEMENT(self, previous=False):
        if not previous:
            return self._current_state == MovementState.QUEUE_MOVEMENT
        else:
            return self._previous_state == MovementState.QUEUE_MOVEMENT
        
    def is_RETRACE_MOVEMENT(self, previous=False):
        if not previous:
            return self._current_state == MovementState.RETRACE_MOVEMENT
        else:
            return self._previous_state == MovementState.RETRACE_MOVEMENT
        