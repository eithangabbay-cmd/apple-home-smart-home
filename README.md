# Apple Home Smart Home — Shelly & Sonoff Integration

**Independent electrical engineering project · Hardware–software integration · Smart-home automation**

I planned and built a multi-vendor smart-home system around **Apple Home**, using smart-control modules from **Shelly** and **Sonoff**. I learned how the devices work at the electrical and software-configuration levels, integrated their supported functions into a unified home-control experience, and configured automation and everyday control.

> **Project scope:** This is a real-world **system integration and configuration** project, **not** a custom app, firmware, PCB, or from-scratch software development project. This repository documents the engineering approach rather than presenting code that I did not write. It is an independent project, not affiliated with Apple, Shelly, or Sonoff.

## Real System Screenshots

These are **screenshots from my own smart-home installation**, not stock images. They illustrate the practical result of integrating connected devices and configuring everyday control through Apple Home.

### Unified Apple Home Dashboard

![Apple Home smart-home dashboard](assets/apple-home-dashboard.png)

*Actual Apple Home dashboard showing a unified interface for lighting, motorized shutters, climate control, and other connected home functions. The interface is displayed in Hebrew.*

### Rule-Based Automations

![Apple Home automations](assets/apple-home-automations.png)

*Actual automation configuration screen, illustrating alarm-related and presence-based triggers. Some automations shown are disabled; the image documents configuration examples rather than claiming that every routine is currently active.*

**Engineering focus:** The technical work behind these screens was studying the electrical and configuration behavior of Shelly and Sonoff devices, connecting supported functions into an Apple Home-centered system, and making the system practical to use. No custom application or firmware was developed.

## Motivation

I wanted to build a home where different connected products behave like parts of one system. Rather than treating each module as an isolated gadget, I worked to understand how electrical devices, physical controls, device settings, network connectivity, and the Apple Home experience fit together.

## What I implemented

- **Multi-vendor integration:** Configured and integrated Shelly and Sonoff smart-home components in an Apple Home-centered setup.
- **Electrical-side learning:** Studied the modules' operating principles, relevant electrical connections, and interaction with existing switches and controlled equipment.
- **Software-side learning:** Learned device configuration, supported functions, ecosystem compatibility, and app-based control.
- **Home functions:** Integrated control of lighting, motorized shutters, and climate control.
- **Automation:** Configured rule-based behavior for more convenient daily use.
- **Practical usability:** Considered physical/manual switches as well as app-based and remote control.
- **Troubleshooting:** Worked through connectivity, configuration, and interoperability issues.

The exact models and connection methods differ across devices and are intentionally not generalized here. Some functions may depend on vendor-specific integrations or compatibility layers; this repository does not assert a single protocol for every device.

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
