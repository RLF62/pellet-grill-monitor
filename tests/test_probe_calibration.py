import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import collector
import probe_calibration


class ProbeCalibrationTests(unittest.TestCase):
    def test_independent_offsets_and_celsius_adjustment(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch.object(probe_calibration, "CONFIG", Path(directory) / "offsets.json"):
                probe_calibration.calibrate("probe1", "200", "204")
                probe_calibration.calibrate("probe2", "100", "102", "C")
                self.assertEqual(probe_calibration.load()["grill"], 0)
                self.assertEqual(probe_calibration.load()["probe1"], 4)
                self.assertAlmostEqual(probe_calibration.load()["probe2"], 3.333, places=3)
                # Entering the currently corrected reading adjusts rather than replaces the offset.
                probe_calibration.calibrate("probe1", "204", "205")
                self.assertEqual(probe_calibration.load()["probe1"], 5)
                probe_calibration.reset("probe1")
                self.assertEqual(probe_calibration.load()["probe1"], 0)

    def test_rejects_bad_channel_and_excessive_correction(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch.object(probe_calibration, "CONFIG", Path(directory) / "offsets.json"):
                with self.assertRaises(ValueError):
                    probe_calibration.calibrate("pellets", "100", "110")
                with self.assertRaises(ValueError):
                    probe_calibration.calibrate("grill", "100", "131")
                self.assertEqual(probe_calibration.load(), probe_calibration.DEFAULT)
                self.assertEqual(probe_calibration.correct(0, 5), 0)

    def test_collector_applies_only_configured_channel(self):
        with patch.object(collector, "read_channels", return_value=[10000, 10000, 10000, 12000]), \
             patch.object(collector.cook_presets, "active_cook", return_value=None), \
             patch.object(collector.probe_calibration, "load", return_value={"grill": 1, "probe1": 2, "probe2": -3}), \
             patch.object(collector, "wifi_signal", return_value=""), \
             patch.object(collector, "pi_temp_f", return_value=100), \
             patch.object(collector, "pellet_percent", return_value=50):
            sample = collector.sample(device=object())
            baseline = collector.thermistor_f(10000)
            self.assertAlmostEqual(sample["grill"], baseline + 1)
            self.assertAlmostEqual(sample["probe1"], baseline + 2)
            self.assertAlmostEqual(sample["probe2"], baseline - 3)


if __name__ == "__main__":
    unittest.main()
