import serial
import time
import os
from flask import Flask, request
from flask_cors import CORS
from dotenv import load_dotenv
from tinydb import TinyDB, Query

# Initialize TinyDB
db = TinyDB("db.json")

# Get environment variables
load_dotenv()
ARDUINO_PORT = os.getenv("ARDUINO_PORT")

# Open serial connection and set default color
arduino = serial.Serial(port=ARDUINO_PORT, baudrate=9600, timeout=2)
time.sleep(2)

# Initialize Flask app with CORS
app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})


# Utils
def get_rgb_str(red, green, blue):
    return f"{red},{green},{blue}"


# Persistence operations
def store_color(rgb):
    db.truncate()
    db.insert({"type": "storedColor", "rgb": rgb})


def get_stored_color():
    Persistent = Query()
    return db.search(Persistent.type == "storedColor")[0]["rgb"]


# Sends the value via the serial connection
def write_read(x):
    arduino.write(bytes(x, 'utf-8'))
    arduino.flush()
    data = arduino.readline()
    return data


# Routes
@app.get("/api/get/")
def get_color():
    return get_stored_color()


@app.post("/api/set/")
def set_color():
    rgb = request.json

    red = rgb["red"]
    green = rgb["green"]
    blue = rgb["blue"]

    store_color(rgb)

    color_string = get_rgb_str(red, green, blue)

    write_read(color_string)

    return rgb


def init():
    storedRGB = get_stored_color()

    red = storedRGB["red"]
    green = storedRGB["green"]
    blue = storedRGB["blue"]

    print(get_rgb_str(red, green, blue))

    write_read(get_rgb_str(red, green, blue))


init()
