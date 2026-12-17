import time
from serial import Serial


class SerialInterface:
    connection: Serial | None

    def __init__(self, port: str | None, baud_rate: int, timeout: int):
        self.port = port
        self.baud_rate = baud_rate
        self.timeout = timeout

    def connect(self):
        self.connection = Serial(
            port=self.port,
            baudrate=self.baud_rate,
            timeout=self.timeout
        )
        # Not sure if this blocks the Flask thread
        time.sleep(self.timeout)

    def send_message_with_response(self, message) -> str | None:
        if self.connection:
            self.connection.write(bytes(message, 'utf-8'))
            self.connection.flush()
            return self.connection.readline().decode()

        return None

    def close(self):
        if self.connection:
            self.connection.close()
