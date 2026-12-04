#!/usr/bin/env python3
"""Read-only, local Shelly Gen2+ status inspection; no control commands."""

import argparse
import ipaddress
import json
import sys
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

# Synthetic demo data. This does NOT represent measurements from the house.
DEMO_INFO = {"model": "DEMO-SHELLY-2PM", "gen": 4}
DEMO_STATUS = {
    "wifi": {"status": "got ip", "rssi": -58},
    "sys": {"uptime": 9132},
    "cover:0": {"state": "stop", "current_pos": 40},
}

def validate_host(raw):
    """Allow local IPv4 addresses only; don't send queries to internet hosts."""
    try:
        host = ipaddress.ip_address(raw)
    except ValueError as exc:
        raise ValueError("Use a local IPv4 address, not a URL or hostname.") from exc
    if host.version != 4 or not (host.is_private or host.is_loopback):
        raise ValueError("Only private/local IPv4 addresses are supported.")
    return str(host)

def get_rpc(host, method, timeout):
    # Only allow explicitly enumerated read-only endpoints.
    if method not in {"Shelly.GetDeviceInfo", "Shelly.GetStatus"}:
        raise ValueError("Unsupported RPC method")
    with urlopen(f"http://{host}/rpc/{method}", timeout=timeout) as response:
        data = json.load(response)
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object from Shelly RPC")
    return data

def summarize(info, status):
    """Extract diagnostics, deliberately excluding MAC, serial and IP fields."""
    lines = [
        f"Model: {info.get('model', 'unknown')}",
        f"Generation: {info.get('gen', 'unknown')}",
    ]
    wifi = status.get("wifi", {})
    if isinstance(wifi, dict):
        lines.append(f"Wi-Fi status: {wifi.get('status', 'unknown')}")
        rssi = wifi.get("rssi")
        if isinstance(rssi, (int, float)) and not isinstance(rssi, bool):
            lines.append(f"Wi-Fi RSSI: {rssi} dBm")
    system = status.get("sys", {})
    if isinstance(system, dict) and isinstance(system.get("uptime"), (int, float)):
        lines.append(f"Uptime: {int(system['uptime'])} seconds")

    device_components = 0
    for name, component in sorted(status.items()):
        if not isinstance(component, dict):
            continue
        if name.startswith("cover:"):
            device_components += 1
            state = component.get("state", "unknown")
            pos = component.get("current_pos")
            suffix = f", {pos}%" if isinstance(pos, (int, float)) else ""
            lines.append(f"{name}: {state}{suffix}")
        elif name.startswith("switch:"):
            device_components += 1
            lines.append(f"{name}: {'on' if component.get('output') is True else 'off' if component.get('output') is False else 'unknown'}")
    if not device_components:
        lines.append("No cover/switch status found (device mode may differ).")
    lines.append("Apple Home connectivity cannot be verified from these RPC results.")
    return "\n".join(lines)

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--host", help="Shelly local/private IPv4 address")
    source.add_argument("--demo", action="store_true", help="Use synthetic values; no network")
    parser.add_argument("--timeout", type=float, default=3.0, help="Per-request timeout in seconds (1–10)")
    args = parser.parse_args(argv)
    if not 1 <= args.timeout <= 10:
        parser.error("--timeout must be between 1 and 10 seconds")
    if args.demo:
        info, status = DEMO_INFO, DEMO_STATUS
        print("SYNTHETIC DEMO — not a measurement from the real installation")
    else:
        try:
            host = validate_host(args.host)
            info = get_rpc(host, "Shelly.GetDeviceInfo", args.timeout)
            status = get_rpc(host, "Shelly.GetStatus", args.timeout)
        except (ValueError, HTTPError, URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
            print(f"Could not read Shelly status: {exc}", file=sys.stderr)
            print("Check local network access and device/API compatibility. Auth-enabled devices may require additional support.", file=sys.stderr)
            return 1
    print(summarize(info, status))
    return 0

if __name__ == "__main__":
    sys.exit(main())
