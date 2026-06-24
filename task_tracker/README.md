# task_tracker

UC-1 — household task tracker. A physical button press logs a recurring chore;
the service tracks "days since", drives ambient displays, and nags via Telegram.

- **Subscribes:** Keybow button topics (`edge-net/keybow/button/N`).
- **Persists:** Postgres `task_log (task, ts)`.
- **Publishes:** `edge-net/app/task/<task>` — JSON `{days_since, due_in, overdue}`
  (retained), consumed by Kindle dashboard / LEDs.
- **Nag:** Telegram bot on interval breach (TODO).

Run: `python -m task_tracker.main`

See [USE-CASES.md UC-1](https://github.com/jackwaddington/edge-net/blob/main/USE-CASES.md).
