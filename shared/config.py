"""Env-driven config shared by all services."""

import os

# MQTT broker = the hub. From a home-network host, reach it via the uplink IP
# or a route to the Edge-NET subnet; override with env in deployment.
MQTT_BROKER = os.environ.get("EDGE_MQTT_BROKER", "10.1.1.1")
MQTT_PORT = int(os.environ.get("EDGE_MQTT_PORT", "1883"))

# Postgres on the home network (db-01). DSN via env — never hardcode secrets.
DB_DSN = os.environ.get("EDGE_DB_DSN", "postgresql://localhost/edge_net")

# Home services
GRAFANA_URL = os.environ.get("EDGE_GRAFANA_URL", "http://192.168.0.216:3000")
PROMETHEUS_URL = os.environ.get("EDGE_PROMETHEUS_URL", "http://192.168.0.216:9090")
