import unittest
from pathlib import Path
from unittest.mock import patch

import app


class LiveProbeTests(unittest.TestCase):
    def setUp(self):
        self.client = app.app.test_client()

    def test_reads_only_selected_channel_and_converts_unit(self):
        class ChannelFile:
            def read_text(self):
                return "10000"
        class Device:
            def __truediv__(self, name):
                self.name = name
                return ChannelFile()
        device = Device()
        with patch.object(app.collector, "find_adc", return_value=device), \
             patch.object(app.collector, "thermistor_f", return_value=200), \
             patch.object(app.probe_calibration, "load", return_value={"grill": 2, "probe1": -3, "probe2": 5}), \
             patch.object(app.update_settings, "load", return_value={"temperature_unit": "C"}):
            response = self.client.get("/api/probe-sensor?channel=probe1")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(device.name, "in_voltage1_raw")
        self.assertEqual(response.json, {"channel": "probe1", "reading": 91.7, "unit": "C"})

    def test_invalid_or_unavailable_input(self):
        self.assertEqual(self.client.get("/api/probe-sensor?channel=pellets").status_code, 400)
        with patch.object(app.collector, "find_adc", side_effect=OSError("missing")):
            self.assertEqual(self.client.get("/api/probe-sensor?channel=grill").status_code, 503)


if __name__ == "__main__":
    unittest.main()
