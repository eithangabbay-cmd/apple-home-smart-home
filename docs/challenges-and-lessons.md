# Engineering Troubleshooting — Three Real Shutter Incidents

These are first-hand incidents from the smart-home installation. Each case distinguishes **observations**, **tests**, **inferences**, and **confirmed outcomes**. Unverified technical causes are not presented as facts.

## Case 1 — Shelly app worked, but the physical wall switch did not

**Symptom:** After setting up a Shelly shutter controller, the wall switch did not operate the shutter. However, once I connected to the Shelly app, I could operate the shutter from the app.

**Initial reasoning:** Because the shutter moved successfully when commanded from the Shelly app, the motor and at least one control path were functional. This narrowed the investigation to the local wall-switch/input path or its configuration, rather than a completely nonfunctional shutter controller.

| Test / action I performed | Result / diagnostic value |
| --- | --- |
| Checked control through the Shelly app | Shutter operated; the controller and motor could respond to app commands |
| Reset the controller through the app | Part of the elimination process; it did not resolve the switch problem |
| Reset / power-cycled the relevant circuit at the electrical panel | Did not resolve the issue |
| Updated the device software | Did not restore wall-switch operation |
| Checked that voltage/power was present at the wall switch | Helped investigate the local input path but did not establish that the switch contacts were functional |
| Swapped the suspect wall switch with a switch from another shutter | The suspect controller/shutter worked with the other switch, isolating the problem to the original switch |

**Confirmed outcome:** The comparison test identified a **faulty physical wall switch**. The problem was not solved by resets or a firmware update.

**Engineering lesson:** A working software control path and a failing physical input path are different symptoms. Comparing equivalent components can be more informative than repeated resets.

> Safety: This is an incident report, **not** instructions for testing live mains wiring or swapping electrical switches. Electrical diagnosis and replacement must be performed by appropriately qualified people.

## Case 2 — Shutter could not be added to Apple Home: calibration hypothesis

**Symptom:** I could not integrate the Shelly shutter controller into Apple Home.

**Approach:** After trying other checks without resolving the issue, I looked for a property that was visible in working examples. In online demonstrations, Apple Home displayed the shutter's opening percentage (for example 0%, 50%, or 100%). I reasoned that the controller might need a **calibration** step to learn the shutter travel range before percentage-based position control could function.

**Hypothesis:** Missing calibration data might explain why percentage positioning was unavailable, and I considered whether that was related to the Apple Home integration difficulty.

**Important distinction:** Calibration and Apple Home **pairing/compatibility** are separate concepts. Shelly documents calibration data for its Cover position-control functionality; that does **not** prove that calibration is a prerequisite for Apple Home pairing. The correct Apple Home connection route also depends on the actual Shelly model and its supported integration method.

**Status:** The calibration idea is a documented **engineering hypothesis**. I have not recorded here whether calibration was performed, what it reported, or whether Apple Home pairing then succeeded. Therefore this case is **not claimed as a resolved fault**.

**How I would validate it:** Confirm exact Shelly model/firmware and Apple Home integration pathway; check calibration/position-control status, then separately observe whether Apple Home pairing succeeds. Compare the two results without assuming causation.

**Technical reference:** [Shelly Cover RPC documentation](https://shelly-api-docs.shelly.cloud/gen2/ComponentsAndServices/Cover/) describes the `pos_control` status field for calibrated position control.

## Case 3 — Multiple shutters stopped responding in Apple Home

**Symptom:** Most shutters stopped responding in Apple Home, but the local wall switches continued to work. One shutter stayed responsive.

| Test | Observation |
| --- | --- |
| Tested the wall controls | Local shutter control still worked |
| Checked Apple Home | Most shutters were unresponsive; one remained functional |
| Restarted the home router | No improvement |
| Restarted the affected smart-control module | Apple Home control recovered |

**Outcome:** Restarting the smart module was an effective **recovery action**.

**What is not known:** No firmware logs, bridge diagnostics or network traces were recorded; the root cause (network, firmware, bridge or state issue) is not established.

## Cross-case lesson

These cases are deliberately different:

- **Case 1:** Local switch failed, but app control worked → isolate the **physical input**.
- **Case 2:** Apple Home integration failed → form a **testable calibration hypothesis**, while distinguishing position control from pairing.
- **Case 3:** Local switches worked, Apple Home failed → isolate the **remote integration/control path**.

The diagnostic work was problem decomposition and comparative testing—not development of new Shelly firmware or electrical hardware.
