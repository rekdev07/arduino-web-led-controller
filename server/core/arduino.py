from .serial_interface import SerialInterface


class Arduino:
    serial_interface: SerialInterface | None

    def __init__(self, port: str | None, baud_rate: int, timeout: int):
        self.port = port
        self.baud_rate = baud_rate
        self.timeout = timeout

    def connect(self):
        self.serial_interface = SerialInterface(
            self.port,
            self.baud_rate,
            self.timeout
        )

        if self.serial_interface:
            self.serial_interface.connect()

    def send_message_with_response(self, message: str) -> str | None:
        if self.serial_interface:
            return self.serial_interface.send_message_with_response(message)

        return None

    def close(self):
        if self.serial_interface:
            self.serial_interface.close()
