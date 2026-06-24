"""UC-1 — household task tracker.

A Keybow (or gamepad) button press logs a recurring chore to Postgres. The
service computes "days since" / overdue state and publishes it for ambient
displays (Kindle, LEDs). A Telegram bot nags when an interval is exceeded.

Scaffold: the MQTT loop and topic wiring are sketched; DB writes and the
Telegram bot are TODO. See edge-net/USE-CASES.md (UC-1).
"""

import json

from shared import topics, mqtt as edge_mqtt

# Which physical button maps to which tracked task.
BUTTON_TASKS = {
    topics.keybow_button(0): "sheets",
    topics.keybow_button(1): "hoover",
    # topics.keybow_button(2): ...,
}

# Nag interval per task, in days.
INTERVALS = {
    "sheets": 14,
    "hoover": 7,
}


def on_message(client, userdata, msg):
    task = BUTTON_TASKS.get(msg.topic)
    if not task:
        return
    log_task(task)                       # TODO: INSERT (task, now()) into Postgres
    publish_state(client, task)


def log_task(task: str) -> None:
    # TODO: shared.db — INSERT INTO task_log (task, ts) VALUES (%s, now())
    print(f"[task_tracker] logged: {task}")


def publish_state(client, task: str) -> None:
    # TODO: compute days_since from the latest DB row; due = days_since >= interval
    state = {"days_since": 0, "due_in": INTERVALS.get(task), "overdue": False}
    client.publish(topics.task_state(task), json.dumps(state), retain=True)


def main() -> None:
    client = edge_mqtt.client("edge-net-task-tracker")
    client.on_message = on_message
    for topic in BUTTON_TASKS:
        client.subscribe(topic)
    client.loop_forever()


if __name__ == "__main__":
    main()
