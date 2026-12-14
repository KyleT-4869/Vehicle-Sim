from collections import deque

class NavAssist:
    # x_target_offset: how much the vehicle will move in the x direction
    # y_target_offset: how much the vehicle will move in the y direction
    # visited[]: used to keep track of visited (x, y) to implement RETRACE_MOVEMENT
    # destination_queue[]: used to keep track of all the destinations the user want the vehicle to travel to.
    def __init__(self): 
        self._x_target_offset = 30
        self._y_target_offset = 30
        self._throttle = 0
        self._steering = 0
        self._visited = []
        self._destination_queue = deque()
     
    def modify_x_offset(self, action):
        if action == "+":
            if self._x_target_offset == 100:
                return
            else:
                self._x_target_offset += 10

        elif action == "-":
            if self._x_target_offset == 0:
                return
            else:
                self._x_target_offset -= 10

    def modify_y_offset(self, action):
        if action == "+":
            if self._y_target_offset == 100:
                return
            else:
                self._y_target_offset += 10

        elif action == "-":
            if self._y_target_offset == 0:
                return
            else:
                self._y_target_offset -= 10

    def modify_x_y(self, action):
        self.modify_x_offset(action)
        self.modify_y_offset(action)

    def get_x_offset(self):
        return self._x_target_offset

    def get_y_offset(self):
        return self._y_target_offset

    def get_throttle(self):
        return self._throttle

    def get_steering(self):
        return self._steering

    def set_throttle(self, throttle):
        self._throttle = throttle

    def set_steering(self, steering):
        self._steering = steering

    def add_to_visited(self, destination):
        self._visited.append(destination)

    def get_destination_from_visited(self):
        return self._visited[-1]

    def remove_from_visited(self):
        self._visited.pop()

    def add_to_destination_queue(self, destination):
        self._destination_queue.append(destination)

    def get_destination_from_queue(self):
        return self._destination_queue[0]

    def remove_from_destination_queue(self):
        self._destination_queue.popleft()

    def clear_destination_queue(self):
        self._destination_queue.clear()

    def get_destination_queue_length(self):
        return len(self._destination_queue)

    def get_visited_length(self):
        return len(self._visited)

    def clear_visited(self):
        self._visited.clear()
