---
title: Operation Ethernet Everywhere All at Gigabit
description: Repurpose the house telephone cabling, move the ASUS router to the garage, and deliver tested gigabit Ethernet around the house.
published: true
date: 2026-08-20T00:00:00.000Z
tags:
editor: markdown
dateCreated: 2026-08-20T00:00:00.000Z
---

# Operation Ethernet Everywhere All at Gigabit

## A Network Infrastructure Event That Got Slightly Out of Hand

> **Status:** COMPLETED
>
> **Completed:** 2026-08-09
>
> **Threat Level:** Blue Cable
>
> **Primary Objective:** Stop sharing Ethernet between approximately 34.6 devices.

## Mission Brief

The plan was simple: move the main ASUS router to the garage and give the office, lounge, spare room, and other useful locations proper gigabit feeds instead of making an expanding population of devices compete for shared and improvised Ethernet connections.

Then somebody said, “Come to think of it, the old phone wiring might be Cat5.”

This phrase is now recognised as a dangerous escalation trigger during homelab projects.

The old phone service had already been disconnected. Inspection showed that the telephone outlets were not connected by mysterious antique voice wire at all, but by Cat5 cable. Multiple runs converged at a roof-space telephone junction immediately designated **Spaghetti Junction**.

The house had, in effect, been concealing structured cabling while wearing a fake moustache and insisting it was only there to make phone calls.

## Systems Involved

- Main ASUS router
- Fibre ONT
- Existing Cat5 telephone runs
- 12-port keystone patch panel
- T568A keystone terminations
- Office gigabit switch
- Lounge gigabit switch
- Spare-room gigabit switch
- AIRPHO AR-GS105 5-port gigabit switch, recalled from storage
- AiMesh nodes
- BEASTPC
- Reese
- Arduino UNO R4 WiFi used by Operation Cupboard Wind Tunnel
- Cable tester, promoted to essential investigative equipment
- One sandwich press, deliberately left without a network interface

## Act I: Spaghetti Junction

The original telephone junction in the roof space contained several Cat5 runs meeting in the traditional format known as “all the cables are here, but none of them have introduced themselves.”

Investigation confirmed two independent runs to the office. This was the decisive discovery:

1. One office run could carry the ONT connection to the garage router's WAN port.
2. The second could carry router LAN back to the office.

That made the router relocation possible without sacrificing the office's wired connection. The remaining useful Cat5 runs could then be converted from retired telephone service into house Ethernet infrastructure.

A 12-port keystone patch panel was installed to organise the runs and allow each cable to be identified, tested, patched, or reserved without returning Spaghetti Junction to its natural state.

The dining/kitchen phone line was not converted. The Committee found no operational requirement for an Ethernet-enabled sandwich press. Reese's previous audition for the role was acknowledged but did not alter the decision.

## Act II: T568A and the Green-Pair Incident

Existing and new keystones were terminated using **T568A**. There is nothing wrong with T568A provided both ends agree on what reality looks like.

During testing, one run reported pins 1 and 2 reversed. The fault was traced to the green pair being punched incorrectly at one end. The keystone was repunched and tested again.

Final cable-tester result:

```text
1 2 3 4 5 6 7 8
```

All eight conductors passed in order. Few sequences in infrastructure engineering are as emotionally satisfying.

The cable tester also replaced the previous run-identification procedure, which involved unplugging multiple switch cables and observing which part of the house became annoyed. This represents measurable progress in both diagnostics and domestic diplomacy.

## Act III: Ethernet Everywhere

The completed physical arrangement is:

```text
Internet
   |
  ONT
   |
   | repurposed Cat5 run: ONT -> router WAN
   |
Main ASUS router (garage)
   |
   +-- patch panel -> office feed -> office gigabit switch
   +-- patch panel -> lounge feed -> lounge gigabit switch
   +-- patch panel -> spare-room feed -> spare-room gigabit switch
   +-- patch panel -> other useful or reserve runs
   +-- AiMesh nodes
```

The main ASUS router now lives in the garage. One repurposed structured cable run carries the ONT connection to its WAN port. Router LAN feeds the house cabling through the patch-panel arrangement.

The office, lounge, and spare room each have a dedicated gigabit feed and a small local gigabit switch for device distribution. The retired AIRPHO AR-GS105 5-port switch was retrieved from storage and returned to active duty, vindicating the long-standing policy of keeping hardware that might one day become useful again.

AiMesh remains in service. One node was moved to the office after the router relocation so wireless coverage could adapt to the new topology while the important stationary devices stopped fighting over ad-hoc Ethernet arrangements.

## Commissioning Results

### Reese Ethernet Link

| Property | Result |
|---|---|
| Interface | `enp1s0f0` |
| Negotiated speed | 1000 Mb/s |
| Duplex | Full |
| Auto-negotiation | On |
| Link detected | Yes |

### Reese to Router Latency

The router at `192.168.50.1` returned:

- 0% packet loss
- approximately 0.67 ms average latency during the test

### BEASTPC to Reese Throughput

`iperf3` commissioning tests produced:

| Direction | Sender | Receiver | Retransmissions |
|---|---:|---:|---:|
| Forward | approximately 820 Mbps | approximately 818 Mbps | — |
| Reverse | approximately 855 Mbps | approximately 848 Mbps | 0 reported by sender |

### BEASTPC Internet Performance

The post-migration internet Speedtest recorded:

| Metric | Result |
|---|---:|
| Ping | 4 ms |
| Download | 942.37 Mbps |
| Upload | 519.17 Mbps |

Daniel's formal commissioning assessment was entered into the record:

> “I'm not complaining at that.”

## Side Investigation: The R4 Chooses the Wrong Radio

Operation Cupboard Wind Tunnel's Arduino UNO R4 WiFi exposed two additional network issues after the topology changed.

First, the R4 remained attached to a weaker AiMesh radio at roughly -75 to -76 dBm. A temporary diagnostic firmware build added active Wi-Fi scanning and found three radios advertising `ASUS_C024_2.4G`:

| BSSID | Approximate RSSI | Identification |
|---|---:|---|
| `04:42:1A:7D:36:C0` | -61 dBm | Garage router |
| `04:42:1A:64:18:E1` | -71 dBm | AiMesh radio |
| `04:42:1A:64:18:D1` | -75 dBm | AiMesh radio |

The R4 was subsequently bound to the garage router, the strongest observed radio at its location.

The active scan endpoint was removed from production firmware because Wi-Fi scanning could disrupt the R4's association. Production firmware retained passive reporting of the current BSSID and RSSI, which provides useful evidence without asking the device to momentarily wander off and inspect the neighbourhood.

## Side Investigation: Which ASUS Checkbox Is Eating mDNS?

The second issue was more theatrical.

While connected over Ethernet, BEASTPC could:

- ping the R4 at `192.168.50.200`
- use `curl` to reach the R4 HTTP API

Arduino IDE could **not**, however, discover the R4's OTA network port. Simply enabling Wi-Fi on BEASTPC caused the OTA device to appear immediately.

This established an important distinction: unicast IP connectivity was healthy, but multicast discovery across the Wi-Fi-to-wired path was not.

The investigation proceeded as follows:

1. The Windows Ethernet profile was checked and changed from Public to Private. Discovery still failed.
2. Tailscale was ruled out.
3. Arduino `mdns-discovery` 1.1.0 was tested directly. It correctly accepted `HELLO` and `START_SYNC`, but saw no R4 while BEASTPC was Ethernet-only.
4. ASUS 2.4 GHz Wireless Professional settings were inspected. AP Isolation was disabled and IGMP Snooping was enabled.
5. IGMP Snooping was temporarily disabled.
6. Arduino IDE immediately discovered:

```text
Arduino UNO R4 WiFi on 192.168.50.200
```

The conclusion was that ASUS IGMP Snooping was interfering with the local Wi-Fi-to-wired mDNS discovery path in this topology. It was left disabled after successful testing.

After approximately 942 Mbps networking had worked perfectly, the final boss was a tiny multicast packet trying to tell a wired computer that an Arduino existed.

## Outcome

- The main ASUS router was moved to the garage.
- A repurposed Cat5 run now carries ONT traffic to router WAN.
- Router LAN now feeds structured Ethernet around the house.
- The office, lounge, and spare room each have dedicated gigabit service and local switching.
- Other useful and reserve runs are organised at a 12-port keystone patch panel.
- AiMesh continues to provide wireless coverage, with one node relocated to the office.
- All eight conductors of the repaired run passed cable testing in order.
- Reese negotiated a full-duplex gigabit link.
- Wired LAN and internet performance met commissioning expectations.
- The R4 was moved from a weak AiMesh association to the garage router.
- The Wi-Fi-to-wired Arduino OTA discovery failure was traced to ASUS IGMP Snooping, which remains disabled.

The house now has proper wired gigabit distribution instead of an informal Ethernet sharing arrangement governed by cable scarcity, switch proximity, and who unplugged what last.

## Casualties

- One incorrectly punched green pair
- The telephone career of several Cat5 cables
- Spaghetti Junction's plausible deniability
- ASUS IGMP Snooping
- The idea that this was merely a router relocation
- Reese's outstanding application to become a sandwich press

## Lessons for Future Daniel

- Old telephone wiring may secretly be Ethernet wearing a fake moustache.
- T568A is fine as long as both ends agree.
- A cable tester is invaluable for both fault-finding and identifying runs.
- Keeping a spare gigabit switch eventually pays off.
- `1 2 3 4 5 6 7 8` is an extremely satisfying sequence.
- A successful ping and HTTP request do not prove multicast discovery works.
- IGMP Snooping can behave badly with mDNS in some network arrangements.
- Active Wi-Fi scanning can disrupt an embedded device's current association; prefer passive reporting in production when it is sufficient.
- “Come to think of it...” is a dangerous phrase during homelab projects.
- The sandwich press still does not require Ethernet.

## Committee Findings

### Root

> “We moved one router.”

### Finch

> “You installed a patch panel, converted the phone system, deployed three switches, repunched a keystone, changed the mesh, modified Arduino firmware, and interrogated multicast.”

### Root

> “Yes. The router is now in the garage.”

### Reese

> “I have full-duplex gigabit Ethernet and remain unavailable for sandwich-press duties.”

### Network Investigations

> “The large packets were innocent. Check which ASUS checkbox is eating mDNS.”

## Final Verdict

Operation Ethernet Everywhere All at Gigabit was declared complete after the Committee confirmed:

- gigabit link negotiation
- low-latency router access
- strong host-to-host throughput
- near-gigabit internet download performance
- correct eight-conductor termination
- functional Wi-Fi-to-wired mDNS discovery after the IGMP Snooping change

**Threat Level Blue Cable has been reduced to Threat Level Neatly Labelled Patch Lead.**

## Related Documentation

- [Network Map](/Infrastructure/Network-Map)
- [Operation Is Reese Being Slowly Baked?](/Operations/Operation-is-Reese-being-slowly-baked)
- [Operation The Router Has Decided Who Deserves Bandwidth](/Operations/Operation-the-router-has-decided-who-deserves-bandwidth)
- [Operation Archive](/Operations/Operation-Archive)

---

## Post-Credits Scene

### Guardians of the Gigabit

Featuring AdGuard, VLANs, and networking decisions nobody technically needed to make.
