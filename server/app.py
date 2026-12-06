import serial
import time
import os
from flask import Flask, request
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

ARDUINO_PORT = os.getenv("ARDUINO_PORT")

arduino = serial.Serial(port=ARDUINO_PORT, baudrate=9600, timeout=2)
time.sleep(2)

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})


def write_read(x):
    arduino.write(bytes(x, 'utf-8'))
    arduino.flush()
    data = arduino.readline()
    return data


@app.post("/api/set/")
def set_color():
    data = request.json

    red = data["red"]
    green = data["green"]
    blue = data["blue"]

    color_string = f"{red},{green},{blue}"

    write_read(color_string)

    return data
