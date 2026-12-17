from dotenv import dotenv_values

env = dotenv_values(".env")


class Config:
    ARDUINO_STATIC_PORT: str | None = env.get("BAUD_RATE", "/dev/ttyUSB0")
    DATABASE: str | None = env.get("DATABASE", "db.sqlite")