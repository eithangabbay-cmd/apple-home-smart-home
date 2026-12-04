# Implementation and Read-Only Diagnostics

## Actual integration work

The home uses commercially available smart-control modules integrated with Apple Home and built-in Apple Home / Shortcuts automation features. Some captured automation rules are disabled. Electrical installation of the water-heater module was performed by an electrician.

## New technical artifact

[`tools/shelly_diag.py`](../tools/shelly_diag.py) is a **newly authored Python 3 read-only diagnostics utility** for compatible **Shelly Gen2+ RPC** devices. It is not a custom home-automation app.

It uses only these HTTP GET requests:

- `/rpc/Shelly.GetDeviceInfo`
- `/rpc/Shelly.GetStatus`

It reports device model, generation, Wi-Fi status/RSSI, uptime, and cover or switch states. It does **not** issue movement commands, change settings, reboot devices or publish IP/MAC identifiers.

```bash
python3 tools/shelly_diag.py --demo
python3 -m unittest discover -s tests -v
# Example only: after confirming a compatible device and local-network authorization
python3 tools/shelly_diag.py --host 192.168.1.50
```

The example IP address is a placeholder. The offline demo is **synthetic**, not a measurement from the apartment. The utility has not yet been validated against the physical installed controller, which may differ in generation or authentication settings.

**Limitations:** Gen1 Shelly devices use a different API; authenticated or unreachable RPC endpoints may fail. A working Shelly local HTTP query does not prove that Apple Home integration is healthy, and a failed query does not establish a root cause. Local HTTP may be unencrypted; use only on a trusted authorized LAN.

The helper is meant to distinguish a device-side status check from the Apple Home interface when diagnosing an incident like [the shutter outage](challenges-and-lessons.md).

## What remains to validate

1. Record the actual Shelly 2PM model generation and firmware without publishing serial numbers.
2. Confirm whether the device exposes the Gen2+ RPC endpoint.
3. Capture a redacted real device status only with permission and after verification.
4. Identify the actual Apple Home pairing path for each product.
