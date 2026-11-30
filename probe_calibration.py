"""Independent one-point corrections for the three temperature inputs.

The operator enters the *currently displayed* monitor temperature and a trusted
reference at the same stable temperature. Values are stored as Fahrenheit offsets
because the collector and history store Fahrenheit regardless of the UI unit.
"""
import json
import math
import os
import tempfile
from pathlib import Path

CONFIG = Path(__file__).resolve().parent / "private" / "probe-calibration.json"
CHANNELS = ("grill", "probe1", "probe2")
DEFAULT = {name: 0.0 for name in CHANNELS}


def load():
    try:
        data = json.loads(CONFIG.read_text())
        if not isinstance(data, dict):
            return dict(DEFAULT)
        result = {}
        for channel in CHANNELS:
            value = float(data.get(channel, 0))
            result[channel] = value if math.isfinite(value) and abs(value) <= 30 else 0.0
        return result
    except (OSError, ValueError, TypeError):
        return dict(DEFAULT)


def _write(data):
    CONFIG.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    fd, path = tempfile.mkstemp(prefix=".probe-calibration-", dir=str(CONFIG.parent))
    try:
        os.fchmod(fd, 0o600)
        with os.fdopen(fd, "w") as out:
            json.dump(data, out)
            out.flush()
            os.fsync(out.fileno())
        os.replace(path, str(CONFIG))
    finally:
        if os.path.exists(path):
            os.unlink(path)


def correct(reading, offset):
    # The existing sampler represents disconnected or invalid sensors as zero.
    if reading is None or reading == 0:
        return reading
    return round(reading + offset, 2)


def calibrate(channel, monitor_reading, reference_reading, unit="F"):
    if channel not in CHANNELS or unit not in ("F", "C"):
        raise ValueError("Unknown temperature input or unit")
    monitor, reference = float(monitor_reading), float(reference_reading)
    if not all(math.isfinite(value) and -20 <= value <= 600 for value in (monitor, reference)):
        raise ValueError("Temperature out of range")
    change_f = (reference - monitor) * (5 / 9 if unit == "C" else 1)
    current = load()
    new_offset = round(current[channel] + change_f, 3)
    if abs(new_offset) > 30:
        raise ValueError("Correction exceeds 30 degrees F")
    current[channel] = new_offset
    _write(current)
    return current


def reset(channel):
    if channel not in CHANNELS:
        raise ValueError("Unknown temperature input")
    current = load()
    current[channel] = 0.0
    _write(current)
    return current
