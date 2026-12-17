from core import Database, Preferences, Arduino
from core.utils import rgb_object_to_str, load_json, object_to_str
from config import Config

from flask import Flask, request
from flask_cors import CORS

arduino = Arduino(Config.ARDUINO_STATIC_PORT, 9600, 2)
arduino.connect()

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})


@app.get("/api/get/")
def get_color():
    database = Database(Config.DATABASE)
    database.connect()

    preferences = Preferences(database)

    color = load_json(preferences.retrieve("color"))

    database.close()

    return color


@app.post("/api/set/")
def set_color():
    database = Database(Config.DATABASE)
    database.connect()

    preferences = Preferences(database)

    rgb = request.json

    preferences.store_or_update("color", object_to_str(rgb))
    database.close()

    color_string = rgb_object_to_str(rgb)

    arduino.send_message_with_response(color_string)

    return rgb


def init():
    database = Database(Config.DATABASE)
    database.connect()

    preferences = Preferences(database)

    color = load_json(preferences.retrieve("color"))
    database.close()

    arduino.send_message_with_response(rgb_object_to_str(color))


init()
