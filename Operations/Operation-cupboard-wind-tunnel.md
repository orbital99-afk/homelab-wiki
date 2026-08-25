---
title: Operation Cupboard Wind Tunnel
description: Build proportional, failsafe cooling and environmental control for the homelab cupboard.
published: true
date: 2026-08-25T00:00:00.000Z
tags: cooling, environmental-monitoring, arduino
editor: markdown
dateCreated: 2026-08-25T00:00:00.000Z
---

# Operation Cupboard Wind Tunnel

> **Warning:** Do not copy passwords, tokens, private keys, or sensitive credentials into operation pages.

## Status

Completed

## Operation Date

2026-07-25

## Completed

2026-07-25

## Recurring

No

## Follow-up

Completed — Wi-Fi/BSSID reliability work

## Mission Brief

Cool the homelab cupboard and control its fan proportionally, so the cabinet could shed heat without running the fan at full speed for every minor temperature change.

The objective was to improve the environment around Reese, not to create an indoor wind tunnel. The operation name was therefore either an accurate engineering description or a warning that the Committee had become too pleased with itself.

## Systems Involved

- Homelab cupboard and cabinet fan
- Arduino UNO R4 WiFi
- UNO R4 WiFi fan controller
- PWM fan control
- Cupboard temperature and exhaust temperature sensors
- Telemetry and exporter integration
- Reese
- Garage router Wi-Fi

This was a separate completed cupboard cooling and environmental-control operation. It was not part of Operation Ethernet Everywhere All at Gigabit. Ethernet Everywhere later changed the surrounding network topology; the Arduino did not assist with pulling Ethernet through the house.

## The Problem

The cupboard needed active cooling, but a useful cooling system had to do more than switch a fan on and leave it screaming at 100 percent forever. It needed to respond to temperature, provide useful telemetry, and fail safely if control or communication was lost.

The design also needed to be tested on the bench before being installed in the cabinet. A fan controller that works only after being installed in the least convenient location in the house is not a finished controller. It is a future incident report.

## Design

The UNO R4 WiFi acted as the cupboard fan controller. It drove the fan using PWM, allowing the fan to run at a percentage appropriate to the observed temperature rather than treating every reading as an emergency evacuation.

Temperature-based hysteresis prevented the control loop from constantly changing its mind around a threshold. The fan could respond to changing conditions without rapidly oscillating between control levels.

The controller also included a failsafe. Loss of control or communication was not allowed to leave the cooling system quietly cooking Reese while the dashboard continued to look emotionally neutral.

## Bench Testing

The controller and fan-control behavior were tested on the bench before cabinet installation. Testing established that:

- PWM control could vary the fan speed across its useful range.
- Temperature-based hysteresis provided stable proportional control.
- The failsafe handled loss of control or communication as intended.
- Telemetry and exporter values could represent the controller state.

Representative fan measurements included approximately 325 RPM at 20 percent and approximately 1620 RPM at 100 percent. The fan was no longer being asked to impersonate a small aircraft merely because the cupboard had experienced a warm afternoon.

## Installation

The completed cabinet installation took place on 2026-07-25. The controller and fan were installed as the cupboard cooling system, with the UNO R4 WiFi providing control and reporting.

The installed arrangement allowed the cupboard to be cooled while the fan ran proportionally. Full speed remained available when conditions required it, but it was no longer the default response to the existence of heat.

## Control Behavior

The fan controller used temperature-based hysteresis and PWM output:

- Temperature determined the requested fan percentage.
- Hysteresis prevented rapid changes around control thresholds.
- PWM translated the requested percentage into fan speed.
- The failsafe protected the cupboard when control or communication was unavailable.

This produced a more useful balance between cooling performance and unnecessary fan noise. The system was allowed to be calm when calm was sufficient.

## Telemetry

Telemetry and exporter integration provided visibility into the cooling system, including:

- Cupboard temperature
- Fan percentage
- Fan RPM
- Controller reachability
- Command age
- Command success

These signals made it possible to distinguish a cool cupboard, a working fan, a reachable controller, and a controller that had stopped reporting. A green-looking dashboard was no longer expected to explain everything by implication.

## Observed Results

Representative post-install observations included:

- Intake temperature: approximately 16.6 degrees C
- Exhaust temperature: approximately 20.2 degrees C
- Reese CPU temperature: approximately 48 degrees C
- Previous Reese CPU range: approximately 55-60 degrees C

The results showed that the cupboard cooling system reduced the surrounding and server temperatures while allowing the fan to operate proportionally instead of unnecessarily at full speed.

## Outcome

Operation Cupboard Wind Tunnel completed its objective. The cupboard received dedicated cooling and environmental control built around the UNO R4 WiFi fan controller. The fan responded to temperature, telemetry exposed the useful operating state, and the failsafe addressed the most important failure mode.

The completed installation improved Reese's observed CPU temperature from the previous approximately 55-60 degrees C range to approximately 48 degrees C in representative post-install observations. The fan was cooling the cupboard without being required to perform a permanent impression of takeoff.

## Later Wi-Fi Reliability Work

As follow-up reliability work, the controller was later bound to the garage router BSSID. This improved the controller's Wi-Fi association behavior in the installed environment.

## Validation

Success was confirmed through:

- Bench testing before cabinet installation.
- PWM fan response from approximately 325 RPM at 20 percent to approximately 1620 RPM at 100 percent.
- Temperature-based hysteresis behavior.
- Failsafe behavior during loss of control or communication.
- Exported telemetry for temperature, fan percentage/RPM, reachability, command age, and command success.
- Post-install temperature observations for cupboard intake, exhaust, and Reese CPU.
- Completed cabinet installation on 2026-07-25.

## Casualties

- One cupboard recruited into a formal cooling programme.
- The fan's hopes of being allowed to run at 100 percent forever.
- The assumption that a cupboard is merely a place where equipment sits and does not have weather.

## Lessons for Future Daniel

- Test control hardware on the bench before installing it in the cabinet.
- Use proportional PWM control when full speed is not always necessary.
- Use hysteresis so temperature control does not oscillate around a threshold.
- Treat reachability, command age, and command success as operational signals, not decorative dashboard numbers.
- Include a failsafe for loss of control or communication.
- Bind Wi-Fi-dependent controllers deliberately when association reliability matters.

## Best Quote

> "The objective was to cool the cupboard, not create an indoor wind tunnel."

## Related Documentation

- [Operation Archive](/Operations/Operation-Archive)
- [Operation Ethernet Everywhere All at Gigabit](/Operations/Operation-ethernet-everywhere-all-at-gigabit) - later network-topology context only; separate operation
- [Operation Is Reese Being Slowly Baked?](/Operations/Operation-is-Reese-being-slowly-baked)
- [Monitoring Infrastructure](/Infrastructure/Monitoring)
- [Monitoring Runbook](/Runbooks/Monitoring)
