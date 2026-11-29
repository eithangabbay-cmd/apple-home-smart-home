# Technical Challenges and Lessons

## Integrating Shelly and Sonoff components

Using devices from **different manufacturers** means understanding each device's setup, supported functions and compatibility constraints. I treated the goal as system-level interoperability, not simply configuring each product independently.

**Takeaway:** Check how a component contributes to the whole system, not only what it can do on its own.

## Hardware–software boundary

The project required me to learn both the **electrical role** of the smart modules and the **software settings and control behavior** that make them useful.

**Takeaway:** Successful integration depends on understanding how real devices and their control interfaces interact.

## Connectivity and reliability

Problems with smart controls may exist in different layers: local operation, module state, connectivity, vendor configuration or Apple Home interaction.

**Takeaway:** Isolate the failure layer before attempting a fix. A responsive app indicator does not always prove that the physical load changed state.

## Manual and remote control

Physical wall controls remain important alongside smartphone operation.

**Takeaway:** A successful smart-home system should be comfortable to operate in normal daily life, not only in a demonstration.

## What I would document next

A specific, redacted troubleshooting example and an automation logic diagram would make the technical work more concrete. These are **proposed portfolio additions**, not claims of already-documented results.

---

This page intentionally avoids inventing code, performance measurements, new hardware designs, or technical incidents that have not been verified.
