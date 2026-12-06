import serial
import time
import os
from flask import Flask, request
from flask_cors import CORS
from dotenv import load_dotenv

# Get environment variables
load_dotenv()
ARDUINO_PORT = os.getenv("ARDUINO_PORT")

# Open serial connection
arduino = serial.Serial(port=ARDUINO_PORT, baudrate=9600, timeout=2)
time.sleep(2)

# Initialize Flask app with CORS
app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})


# Sends the value via the serial connection
def write_read(x):
    arduino.write(bytes(x, 'utf-8'))
    arduino.flush()
    data = arduino.readline()
    return data


# Routes
@app.post("/api/set/")
def set_color():
    data = request.json

    red = data["red"]
    green = data["green"]
    blue = data["blue"]

    color_string = f"{red},{green},{blue}"

    write_read(color_string)

    return data
