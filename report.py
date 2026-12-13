import time

class Report:
    def __init__(self):
        self._general_messages = {}
        self._vehicle_status = ""

    def set_general_message(self, message):
        self._general_messages[message] = time.monotonic()

    # This function check to see if the life time of a general messsage has expired or not, if yes then remove it.
    def validate_general_messages_lifetime(self):
        to_be_removed = []
        current_time = time.monotonic()

        for message in self._general_messages:
            elapsed_time = current_time - self._general_messages[message]

            if elapsed_time >= 3.0:
                to_be_removed.append(message)

        if len(to_be_removed) != 0:
            for message in to_be_removed:
                self._general_messages.pop(message)

    def set_vehicle_status(self, vehicle_status):
        self._vehicle_status = vehicle_status

    # This function compile the vehicle status and all the general messages together and return them.
    def compile_report(self):
        report = ""
        self.validate_general_messages_lifetime()

        report += self._vehicle_status

        if len(self._general_messages) != 0:
            for message in self._general_messages:
                report += message

        return report
    