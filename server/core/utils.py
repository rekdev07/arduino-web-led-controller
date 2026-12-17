from .types import RGBObject

from typing import Any
import json


def rgb_object_to_str(rgb: RGBObject):
    red = rgb["red"]
    green = rgb["green"]
    blue = rgb["blue"]

    return f"{red},{green},{blue}"


def load_json(json_str: str):
    return json.loads(json_str)


def object_to_str(obj: Any):
    return json.dumps(obj)
