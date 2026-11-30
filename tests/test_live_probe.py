import unittest
from unittest.mock import patch

import app


class LiveProbeTests(unittest.TestCase):
    def setUp(self):
        self.client = app.app.test_client()

    def test_direct_readings_and_unit_conversion(self):
        with patch.object(app.collector, "find_adc", return_value=object()), \
             patch.object(app.collector, "read_channels", return_value=[10000, 10000, 0, 12000]) as read, \
             patch.object(app.collector, "thermistor_f", side_effect=[200, 200, 0]), \
             patch.object(app.probe_calibration, "load", return_value={"grill": 2, "probe1": -3, "probe2": 5}), \
             patch.object(app.update_settings, "load", return_value={"temperature_unit": "C"}):
            response = self.client.get("/api/probe-sensor")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["readings"], {"grill": 94.4, "probe1": 91.7, "probe2": None})
        self.assertEqual(response.json["unit"], "C")
        read.assert_called_once_with(unittest.mock.ANY, count=1)

    def test_adc_unavailable(self):
        with patch.object(app.collector, "find_adc", side_effect=OSError("missing")):
            self.assertEqual(self.client.get("/api/probe-sensor").status_code, 503)


if __name__ == "__main__":
    unittest.main()
