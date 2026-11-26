"""Deadpan Forecasts for Cities That Do Not Exist — make.fun entry.

Emits one deadpan weather forecast for an invented city, at most
160 characters, to entry.txt. Standard library only.
"""

import os
import sys

FORECAST = (
    "Dunmarrow: 11C, winds 45 km/h, "
    "warm coins drizzling in from the east. "
    "Residents should keep pockets open and heads down."
)

LIMIT = 160


def fail(reason):
    sys.stderr.write("error: " + reason + "\n")
    sys.exit(1)


def check_forecast(text):
    if not isinstance(text, str) or not text.strip():
        fail("forecast is empty")
    if len(text) > LIMIT:
        fail("forecast is %d characters, over the %d limit" % (len(text), LIMIT))
    if "\n" in text or "\r" in text:
        fail("forecast must be a single line")
    if "\t" in text:
        fail("forecast must not contain tab characters")
    return text


def out_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def run():
    line = check_forecast(FORECAST)
    path = out_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(line)
    with open(path, "r", encoding="utf-8", newline="") as back:
        saved = back.read()
    if saved != line:
        fail("read-back mismatch: entry.txt does not hold the forecast")
    if len(saved.encode("utf-8")) != len(line.encode("utf-8")):
        fail("read-back mismatch: byte length changed on disk")
    if saved.endswith("\n") or saved.endswith("\r"):
        fail("read-back mismatch: trailing newline slipped in")
    print("wrote %d characters to %s" % (len(line), path))


if __name__ == "__main__":
    run()
