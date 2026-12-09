class State:
    def __init__(self):
        self._AT_REST = True
        self._KEY_MOVEMENT = False
        self._CLICK_MOVEMENT = False
        self._QUEUE_MOVEMENT = False
        self._RETRACE_MOVEMENT = False

    def set_AT_REST(self):
        self._AT_REST = True
        self._KEY_MOVEMENT = False
        self._CLICK_MOVEMENT = False
        self._QUEUE_MOVEMENT = False
        self._RETRACE_MOVEMENT = False

    def set_KEY_MOVEMENT(self):
        self._KEY_MOVEMENT = True
        self._AT_REST = False
        self._CLICK_MOVEMENT = False
        self._QUEUE_MOVEMENT = False
        self._RETRACE_MOVEMENT = False

    def set_CLICK_MOVEMENT(self):
        if self._KEY_MOVEMENT:
            return
        else:
            self._CLICK_MOVEMENT = True
            self._QUEUE_MOVEMENT = False
            self._RETRACE_MOVEMENT = False
            self._AT_REST = False

    def set_QUEUE_MOVEMENT(self):
        if self._KEY_MOVEMENT or self._CLICK_MOVEMENT:
            return
        else:
            self._QUEUE_MOVEMENT = True
            self._RETRACE_MOVEMENT = False
            self._AT_REST = False

    def set_RETRACE_MOVEMENT(self):
        if self._KEY_MOVEMENT or self._CLICK_MOVEMENT:
            return
        else:
            self._RETRACE_MOVEMENT = True
            self._QUEUE_MOVEMENT = False
            self._AT_REST = False

    def is_AT_REST(self):
        return self._AT_REST

    def is_KEY_MOVEMENT(self):
        return self._KEY_MOVEMENT

    def is_CLICK_MOVEMENT(self):
        return self._CLICK_MOVEMENT

    def is_QUEUE_MOVEMENT(self):
        return self._QUEUE_MOVEMENT

    def is_RETRACE_MOVEMENT(self):
        return self._RETRACE_MOVEMENT