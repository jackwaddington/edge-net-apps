"""Single source of truth for Edge-NET MQTT topic names.

Mirrors the topics in capabilities.yaml. Every service imports from here so a
publisher and a subscriber can never drift apart on a topic string.

Namespace: edge-net/<node>/<...>
"""

PREFIX = "edge-net"


# ── Keybow (built) ───────────────────────────────────────────────────────────
def keybow_button(n: int) -> str:
    return f"{PREFIX}/keybow/button/{n}"      # payload: "press"


def keybow_led(n: int) -> str:
    return f"{PREFIX}/keybow/led/{n}"         # payload: "r,g,b"


# ── Gamepad (scaffold) ───────────────────────────────────────────────────────
GAMEPAD_BUTTONS = ("a", "b", "x", "y", "start", "select")


def gamepad_button(name: str) -> str:
    return f"{PREFIX}/gamepad/button/{name}"  # payload: "press" / "release"


def gamepad_axis(axis: str) -> str:
    return f"{PREFIX}/gamepad/axis/{axis}"    # axis in {"x","y"}, payload: "0".."1023"


GAMEPAD_LED = f"{PREFIX}/gamepad/led"         # payload: "r,g,b"
GAMEPAD_LED_CLEAR = f"{PREFIX}/gamepad/led/clear"


# ── GFX (stub — topics proposed) ─────────────────────────────────────────────
def gfx_button(name: str) -> str:
    return f"{PREFIX}/gfx/button/{name}"      # name in a,b,c,d,e


GFX_DISPLAY = f"{PREFIX}/gfx/display"         # payload: render command (TBD)


# ── Plasma / strip (stub) ────────────────────────────────────────────────────
PLASMA_LED = f"{PREFIX}/plasma/led"


# ── Automation (stub) ────────────────────────────────────────────────────────
def automation_relay(n: int) -> str:
    return f"{PREFIX}/automation/relay/{n}"   # n in 1..3, payload: on/off


# ── Application-level topics (above any single device) ───────────────────────
# Services publish these; the kindle_dashboard / displays aggregate them.
def task_state(task: str) -> str:
    return f"{PREFIX}/app/task/{task}"        # payload: JSON {days_since, due, overdue}
