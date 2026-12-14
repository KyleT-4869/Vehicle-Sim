from enum import Enum

class MovementState(Enum):
    AT_REST = 1             # When vehicle is at rest.
    KEY_MOVEMENT = 2        # When vehicle is being manually controlled with WASD keys.
    CLICK_MOVEMENT = 3      # When vehicle is heading to a location set by mouse click.
    QUEUE_MOVEMENT = 4      # When vehicle is heading to multiple locations set by the user.
    RETRACE_MOVEMENT = 5    # When vehicle is retracing the movement of the previous states.
    FULL_MANUAL = 6

class State:
    def __init__(self):
        self._current_state = MovementState.AT_REST
        self._previous_state = MovementState.AT_REST

    def set_state(self, next_state):
        if self._current_state == next_state:
            return

        self._previous_state = self._current_state
        self._current_state = next_state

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

    def is_FULL_MANUAL(self, previous=False):
        if not previous:
            return self._current_state == MovementState.FULL_MANUAL
        else:
            return self._previous_state == MovementState.FULL_MANUAL
        