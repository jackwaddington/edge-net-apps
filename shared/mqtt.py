"""Thin paho-mqtt wrapper — connect to the Edge-NET hub broker."""

import paho.mqtt.client as mqtt

from . import config


def client(client_id: str) -> mqtt.Client:
    """A connected MQTT client. Caller adds on_message / subscribe / loop."""
    c = mqtt.Client(client_id=client_id)
    c.connect(config.MQTT_BROKER, config.MQTT_PORT, keepalive=60)
    return c
