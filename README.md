# edge-net-apps

The **software layer** of [Edge-NET](https://github.com/jackwaddington/edge-net) —
the services that sit *above* the MQTT line. Where the node repos are firmware
flashed to individual devices, these are application services that run on a host
(a VM on pve1 or a Pi) and orchestrate behaviour across nodes.

A monorepo on purpose: every service shares the same MQTT client, the same Postgres
models, and — critically — the same **topic schema**. Keeping them in one repo
stops the topic names drifting between a publisher and a subscriber.

## Layout

```
edge-net-apps/
  shared/            # common code — import from every service
    topics.py        #   single source of truth for MQTT topic names
    mqtt.py          #   thin paho-mqtt wrapper (connect to the hub broker)
    db.py            #   Postgres connection (home network, via uplink)
    config.py        #   broker/db hosts, env-driven
  task_tracker/      # UC-1: log chores, "days since", Telegram nag
  timelapse/         # UC-2: Pi Zero camera status + latest frame
  monitoring/        # UC-3: Prometheus/Grafana → GFX / Kindle
  kindle_dashboard/  # UC-4: generate + serve the Kindle PNG
```

Each service is a folder with its own `main.py` and README. They share `shared/`.

## The line

```
   physical devices (firmware repos)   ── below MQTT, rigid, per-device
   ─────────────── MQTT broker (hub) ───────────────
   these services (edge-net-apps)      ── above MQTT, logical, co-located
```

A service never talks to a device directly — only to topics. See
[capabilities.yaml](https://github.com/jackwaddington/edge-net/blob/main/capabilities.yaml)
for the device IO and [USE-CASES.md](https://github.com/jackwaddington/edge-net/blob/main/USE-CASES.md)
for what each service is for.

## Running

Each service is independently runnable:

```bash
python -m task_tracker.main
```

Config is env-driven (broker host, DB DSN) — see [shared/config.py](shared/config.py).

## Deployment

All services target one host with the ethernet uplink to the home network (for
Postgres / Grafana / LLM access). Standalone Edge-NET still works without them —
they add the persistent and analytical layer, they aren't load-bearing for the
nodes themselves.

## Status

Scaffold. `shared/` defines the contracts; services are stubs pending their
use cases being specced.
