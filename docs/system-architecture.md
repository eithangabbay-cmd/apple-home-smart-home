# Architecture — Verified vs. Pending

The user-facing interface is **Apple Home**, with commercial Shelly, Sonoff and other home-control devices. This is a **logical communication diagram**, not a mains wiring diagram.

```mermaid
flowchart LR
    Phone["iPhone / Apple Home"] --> Integr["Apple Home integration"]
    Network["Home Wi-Fi / LAN"] --- Integr
    Integr -. "route to verify" .-> Shelly["Shelly 2PM — shutters"]
    Integr -. "Matter pairing to verify" .-> Mini["Sonoff MINI R4M — lights"]
    Integr -. "route to verify" .-> Duo["Sonoff two-channel — lights"]
    Integr -. "route to verify" .-> Boiler["Sonoff DIN-rail — water heater"]
    Integr -. "route to verify" .-> Sensibo["Sensibo — A/C"]
    Wall["Physical wall controls"] --> Shelly
    Wall --> Mini
    Wall --> Duo
```

Solid arrows show known user-interface/local-control roles. Dotted lines represent **Apple Home connection paths not yet verified**. A device visible in Apple Home may connect by Matter, native HomeKit or a compatible bridge. Wi-Fi alone does not identify which route was used.

## Device inventory

| Reported device | Function | Verification outstanding |
| --- | --- | --- |
| Shelly 2PM shutter controller | Motorized shutters | Exact generation / firmware and route to Apple Home |
| Sonoff MINI R4M | Lighting | Confirm whether it is paired via Matter |
| Sonoff Duo / 2GS | Two-channel lighting | Exact SKU, integration method |
| Sonoff DIN-rail controller | Water heater | Exact SKU, ecosystem route |
| Sensibo | Air conditioning | Model and integration route |

This list reflects previously reported equipment, **not a new physical inspection**. Do not publish IP addresses, MAC addresses, pairing codes, serial numbers or detailed wiring information.

## How to close the gaps

Check physical model labels and firmware; inspect Apple Home accessory details and any vendor/bridge settings; then replace each dashed line with an observed connection path. The electrical-panel installation was performed by an electrician.
