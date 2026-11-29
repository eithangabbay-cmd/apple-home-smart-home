# System Architecture and Scope

## Project context

I integrated **Shelly** and **Sonoff** smart-control components into an **Apple Home-centered** smart-home setup. The work covered lighting, motorized shutters, and climate control, while considering both physical switches and software-based control.

## Functional requirements

1. Unified control experience for everyday home functions.
2. Integration of devices from different vendors.
3. Lighting, motorized shutters, and climate-control functions.
4. Preservation of convenient manual controls.
5. Useful rule-based automations.
6. Structured diagnosis of connectivity and integration problems.

## Conceptual layers

| Layer | Responsibility |
| --- | --- |
| Electrical devices and local controls | Smart modules, controlled loads, wall switches, and physical behavior |
| Device configuration | Shelly / Sonoff setup, available settings, and ecosystem compatibility |
| Integrated home experience | Apple Home-centered access and automated behavior |

The actual connection path can vary by model. This diagram is **conceptual**, not a claim that all devices have identical connectivity or direct native HomeKit support.

```mermaid
flowchart LR
    Switch[Physical controls] --> Devices[Shelly and Sonoff components]
    Setup[Device setup and integration] --> Devices
    Apple[Apple Home-centered controls] --> Setup
    Devices --> Functions[Lights, shutters, climate control]
```

## Engineering boundaries

This was integration and configuration of commercially available devices, **not** custom electronics, firmware or application development. No detailed wiring diagrams, installation steps, sensitive configuration or home security information are included. The work described here does not establish who performed regulated electrical installation work.
