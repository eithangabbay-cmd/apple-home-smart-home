# Apple Home Smart Home — Shelly & Sonoff Integration

**Independent electrical engineering project · Hardware–software integration · Smart-home automation**

I planned and built a multi-vendor smart-home system around **Apple Home**, using smart-control modules from **Shelly** and **Sonoff**. I learned how the devices work at the electrical and software-configuration levels, integrated their supported functions into a unified home-control experience, and configured automation and everyday control.

> **Project scope:** This is a real-world **system integration and configuration** project, **not** a custom app, firmware, PCB, or from-scratch software development project. This repository documents the engineering approach rather than presenting code that I did not write. It is an independent project, not affiliated with Apple, Shelly, or Sonoff.

## Project in Practice: Apple Home Dashboard

<img src="assets/apple-home-dashboard-2.png" alt="Real Apple Home dashboard showing integrated lighting, motorized shutters, air conditioning and connected devices" width="850">

*Figure 1 — Actual Apple Home dashboard (Hebrew interface). The complete view includes lighting, motorized shutters, air conditioning, a smart boiler switch, a connected robot vacuum, and a smart door lock. It illustrates unified control and monitoring of devices from different manufacturers; it does not mean every device is a Shelly or Sonoff product.*

The screenshot shows the **user-facing result** of bringing components from different manufacturers into a usable, unified system. It does not represent custom software that I wrote.

## Motivation

I wanted to build a home where different connected products behave like parts of one system. Rather than treating each module as an isolated gadget, I worked to understand how electrical devices, physical controls, device settings, network connectivity, and the Apple Home experience fit together.

## What I implemented

- **Multi-vendor integration:** Configured and integrated Shelly and Sonoff smart-home components in an Apple Home-centered setup.
- **Electrical-side learning:** Studied the modules' operating principles, relevant electrical connections, and interaction with existing switches and controlled equipment.
- **Software-side learning:** Learned device configuration, supported functions, ecosystem compatibility, and app-based control.
- **Home functions:** Integrated control of lighting, motorized shutters, and climate control.
- **Automation:** Configured alarm-triggered and iPhone location/presence-triggered rules through Apple Home and Shortcuts for more convenient daily use.
- **Practical usability:** Considered physical/manual switches as well as app-based and remote control.
- **Troubleshooting:** Worked through connectivity, configuration, and interoperability issues.

The exact models and connection methods differ across devices and are intentionally not generalized here. Some functions may depend on vendor-specific integrations or compatibility layers; this repository does not assert a single protocol for every device.

## Trigger-Based Automation: Alarm and iPhone Location

<img src="assets/apple-home-automations.png" alt="Actual Apple Shortcuts automation screen, with alarm-clock and arrival/departure triggers" width="420">

*Figure 2 — Actual automation list from Apple's Shortcuts app (Hebrew interface), showing examples of the conditional routines I configured.*

I created **event-driven conditions** using built-in Apple automation tools rather than writing a custom app:

- **Alarm-clock triggers:** Automations associated with iPhone alarms, including wake-up and morning-routine alarms.
- **Home arrival and departure triggers:** Automations based on household presence, such as **when the last person leaves home** or **when the first person arrives home**.
- **iPhone location awareness:** The location-based conditions use Apple's iPhone **Location Services / GPS-based geofencing** and relevant **Find My / Share My Location** settings to determine presence. Find My supports location sharing; the automation rules themselves are configured through Apple's Home and Shortcuts ecosystem, **not by coding a GPS-tracking application**.

Some routines in this screenshot are **disabled**. The image demonstrates the triggers and conditions I configured, not that every visible automation was enabled at the time of capture. It also does not document the specific actions executed by each routine.

**Engineering significance:** I combined physical-device integration with event-based control logic, using both time/event triggers and location/presence conditions to automate everyday interactions.

## Smart Water Heater — Electrical Panel Integration

<img src="assets/IMG_1031.jpeg" alt="Original photograph of the Sonoff DIN-rail smart controller in the home's electrical distribution board" width="520">

*Figure 3 — My actual electrical-panel photo showing the Sonoff DIN-rail smart controller used for smart water-heater control. The electrical work was performed by an electrician.*

This was one of the more challenging parts of the project. I initially avoided working around the electrical distribution board, then independently researched how residential panels and their protective and switching devices are organized, and explored how a smart controller could fit into the existing water-heating system.

- **Independent technical research:** Studied the relevant components, their functions, and Sonoff DIN-rail controller integration.
- **Safety-conscious planning:** Recognized the risks of making modifications inside an electrical distribution board and **arranged for an electrician to carry out the electrical installation**, rather than performing it myself.
- **Smart-home integration:** Configured the installed controller for remote water-heater control and inclusion in the broader home automation setup.

**Engineering lesson:** Integrating a physical device into a smart-home system involves understanding the electrical environment, selecting an appropriate integration approach, and knowing when a task requires a qualified professional. This is a project showcase, not wiring guidance or an installation tutorial.

## System architecture

```mermaid
flowchart TD
    User[Home user]
    UI[Apple Home interface]
    CFG[Vendor configuration and integration]
    SH[Shelly components]
    SO[Sonoff components]
    LOAD[Home functions: lights / shutters / climate control]
    SW[Physical switches and local controls]

    User --> UI
    User --> SW
    UI --> CFG
    CFG --> SH
    CFG --> SO
    SH --> LOAD
    SO --> LOAD
    SW -. local operation .-> LOAD
```

*Conceptual functional diagram only. It is neither an electrical wiring diagram nor an exact statement of each device's network route.*

## Engineering skills demonstrated

| Area | How it applied |
| --- | --- |
| Independent learning | Studied unfamiliar components from electrical connections through software behavior |
| Hardware–software integration | Combined physical smart-control modules with configuration and control software |
| Systems thinking | Treated separate devices and controls as one usable home system |
| Automation logic | Configured rules and interactions without claiming custom application code |
| Troubleshooting | Isolated problems across local operation, device configuration, connectivity, and app behavior |
| User experience | Balanced smartphone control with practical, familiar wall-switch use |

## Documentation

- [System architecture](docs/system-architecture.md)
- [Implementation approach](docs/implementation.md)
- [Technical challenges and lessons](docs/challenges-and-lessons.md)
- [Photos and screenshots: safety guidelines](assets/README.md)

## What this repository does **not** claim

I did **not** develop the Shelly or Sonoff hardware, create a custom circuit board, write device firmware, or develop an Apple Home application. There is no original application source code in this repository because the main engineering work was **integration, configuration, and testing**.

For safety and privacy, I have not included wiring instructions, electrical-panel layouts, Wi-Fi/network identifiers, passwords, pairing codes, serial numbers, home address, or access-control details. Any electrical work must comply with applicable regulations and be performed by appropriately qualified people where required.

## About me

Electrical Engineering student at Tel Aviv University. Interested in connected hardware, system-level engineering, practical troubleshooting, and the interaction between physical systems and software.

---

**Topics:** `smart-home` · `apple-home` · `homekit` · `shelly` · `sonoff` · `hardware-software-integration` · `automation`
