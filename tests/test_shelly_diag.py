"""Offline unit tests for tools/shelly_diag.py; no physical device needed."""

import importlib.util
import pathlib
import unittest

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "tools" / "shelly_diag.py"
spec = importlib.util.spec_from_file_location("shelly_diag", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class ShellyDiagnosticsTests(unittest.TestCase):
    def test_shutter_summary_without_identifiers(self):
        info = {"model": "TEST-2PM", "gen": 4, "mac": "SENSITIVE"}
        status = {"wifi": {"status": "got ip", "rssi": -58, "sta_ip": "PRIVATE"},
                  "sys": {"uptime": 180}, "cover:0": {"state": "stop", "current_pos": 40}}
        output = module.summarize(info, status)
        self.assertIn("cover:0: stop, 40%", output)
        self.assertIn("Wi-Fi RSSI: -58 dBm", output)
        self.assertNotIn("SENSITIVE", output)
        self.assertNotIn("PRIVATE", output)
        self.assertIn("Apple Home connectivity cannot be verified", output)

    def test_switch_output(self):
        output = module.summarize({"model": "TEST"}, {"switch:0": {"output": True}})
        self.assertIn("switch:0: on", output)

    def test_reject_public_host(self):
        for addr in ["8.8.8.8", "https://192.168.1.5", "example.com", "::1"]:
            with self.subTest(addr=addr), self.assertRaises(ValueError):
                module.validate_host(addr)
        self.assertEqual(module.validate_host("192.168.1.5"), "192.168.1.5")

    def test_demo(self):
        self.assertEqual(module.main(["--demo"]), 0)

if __name__ == "__main__":
    unittest.main()
