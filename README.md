# Apple Home Smart Home — Shelly & Sonoff Integration

**Personal engineering project | Commercial device integration, troubleshooting and local-network diagnostics**

I integrated smart-control modules from multiple vendors into an **Apple Home-centered** home setup. The practical work was configuration, system integration and troubleshooting—not custom PCB or firmware development. This repo documents **three real troubleshooting incidents**, including a confirmed faulty wall switch and a successful calibration-led integration, and includes a small **read-only Python diagnostics utility** developed as a follow-up example.

## What it looks like

<img src="assets/apple-home-dashboard-2.png" alt="My Apple Home dashboard with lights, shutters, AC, boiler and other connected devices" width="780">

*Actual Apple Home dashboard. Devices visible here come from different brands; they do not all connect through Shelly or Sonoff.*

## A real troubleshooting case: shutters offline in Apple Home

**Symptom:** Most motorized shutters stopped responding in Apple Home, while the wall switches still operated them. One shutter continued to respond normally.

**How I isolated it:**
1. **Local electrical control still worked** → the shutters and physical switch path were operational, so the fault was less likely to be the motor or the mains feed.
2. **Failure was seen in Apple Home, not at the switch** → investigated the smart-control / connectivity layer.
3. **Router restart did not fix the problem** → a general router reboot alone was insufficient.
4. **Restarting the affected smart-control module restored operation** → a device-side restart was the effective recovery in this incident.

**Outcome:** Apple Home shutter control returned after the module restart.

**What this proves—and does not:** This was a practical isolation and recovery process. It does **not** establish the underlying root cause (firmware, integration or network state would need additional logs and controlled tests).

See the [troubleshooting case study](docs/challenges-and-lessons.md).

## More hands-on fault isolation: switch failure and calibration hypothesis

Two additional installation problems show how I approached the system as separate **motor, controller, physical-input and software-integration** layers:

**1. Physical shutter switch did not work, but Shelly app control did.** I tried resetting the module through the app, restarting its circuit, updating software and checking that power reached the switch. The decisive comparison was exchanging the suspect wall switch with a working shutter switch: the control then worked, identifying the **original switch as faulty**. This was a comparative diagnostic process rather than a software bug. (Electrical inspection and switch replacement are tasks for qualified people.)

**2. The Shelly shutter would not connect to Apple Home.** After other checks failed, I noticed that working demonstrations displayed the shutter's precise opening percentage. I hypothesized that the controller might need **cover calibration** to establish its position range. **I performed the calibration, then successfully connected the shutter to Apple Home.** This documents what resolved my specific setup, not proof that calibration is universally required for Apple Home pairing (the actual integration path and device compatibility also matter).

The full observed sequences, conclusions and unresolved questions are in [three troubleshooting case studies](docs/challenges-and-lessons.md).

## Hardware inventory (reported devices)

| Device | Role | Confidence / integration note |
| --- | --- | --- |
| **Shelly 2PM shutter controller** | Motorized shutter control | Reported installed; exact revision/firmware and Apple Home connection path not yet verified |
| **Sonoff MINI R4M** | Smart lighting / switch control | Reported device; whether paired via Matter to Apple Home must be checked on-site |
| **Sonoff 2-gang smart switch (Duo / 2GS)** | Two-channel lighting | Reported configuration work; precise SKU and Apple Home route unverified |
| **Sonoff DIN-rail controller** | Water-heater switching | Actual photo below; electrical installation done by an electrician; exact SKU not recorded |
| **Sensibo** | Air-conditioning interface | Reported existing home device; Apple Home route not verified here |

Other items visible in the dashboard (such as a robot vacuum and smart lock) are part of the wider system but are **not** claimed as custom integrations or assigned unverified protocols.

## System block diagram

```mermaid
flowchart TB
    P["User / iPhone"] --> H["Apple Home app"]
    P --> S["Physical wall switches"]
    H --> A["Apple Home integration layer"]
    N["Home Wi-Fi / LAN"] --- A
    A -. "Model-specific route to confirm" .-> SH["Shelly 2PM: shutters"]
    A -. "Matter pairing, if enabled / to confirm" .-> SM["Sonoff MINI R4M: lights"]
    A -. "Integration route to confirm" .-> SD["Sonoff 2-gang: lights"]
    A -. "Integration route to confirm" .-> B["Sonoff DIN-rail: boiler"]
    A -. "Integration route to confirm" .-> AC["Sensibo: A/C"]
    S --> SH
    S --> SM
    S --> SD
```

**Legend:** Solid arrows = user interface or known local-control relationship; dotted arrows = integration paths that must still be checked (native Matter, HomeKit, compatible bridge or other supported route). **Wi-Fi/LAN is the home network, not proof of any particular Apple Home pairing protocol.** This is a *logical communication diagram*, not a wiring plan.

[Architecture details and connection-path checklist](docs/system-architecture.md)

## Original diagnostic artifact: Shelly status inspector

This repository now includes a small **Python read-only diagnostic helper** for Shelly Gen2+ local RPC devices: [`tools/shelly_diag.py`](tools/shelly_diag.py).

It reads **device information, Wi-Fi state, uptime and cover/switch status** over local HTTP. It deliberately does not send shutter movement commands, and it avoids printing device IDs / IP addresses. The code was prepared as a new experimental portfolio artifact with AI assistance and uses synthetic demo/test data only; it has **not yet been validated against my physical Shelly controller** and cannot diagnose Apple Home connectivity on its own.

```bash
python3 tools/shelly_diag.py --demo
python3 -m unittest discover -s tests -v
# Only after verifying a compatible, authorized local Shelly device:
python3 tools/shelly_diag.py --host 192.168.1.50
```

The last address is an **example only**. No credentials, IP addresses, or readings from my home are stored here. [Implementation and compatibility notes](docs/implementation.md).

## Apple automation examples

<img src="assets/apple-home-automations.png" alt="My Apple Shortcuts automation list with alarm and arrival/departure triggers" width="360">

*Actual Apple automations screen. Some listed automations are disabled.*

I configured event-based routines using Apple's built-in Home / Shortcuts tools: alarm-triggered actions and arrival/departure conditions based on the Apple ecosystem's presence features. This is **configuration, not a custom automation app**.

## Smart water heater

<img src="assets/IMG_1031.jpeg" alt="My Sonoff DIN-rail controller in the household electrical panel" width="460">

*Actual panel photo. I researched the controller and the system; **an electrician performed the electrical installation**. I then configured it for smart-home control. This is not a wiring tutorial.*

## Next validation steps

- Record exact model labels and firmware versions **without publishing serial numbers**.
- Confirm whether each controller reaches Apple Home via **Matter, native HomeKit or a bridge**, then replace dotted diagram routes with verified links.
- Collect a redacted diagnostic snapshot before/after a future reproducible failure; distinguish observation from suspected root cause.
- Run the Python helper against a confirmed compatible Shelly **on an authorized local network** and document results, if it works as expected.

**Scope:** This project illustrates device integration, structured troubleshooting and an experimental diagnostic tool. It does not claim electrical installation, original Shelly/Sonoff firmware or custom hardware design. Some communications and model details remain unverified.

---

**EE student, Tel Aviv University** · [Full system notes](docs/system-architecture.md) · [Incident](docs/challenges-and-lessons.md) · [Photos](assets/README.md)
