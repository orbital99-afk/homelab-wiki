---
title: Operation Ethernet Everywhere All at Gigabit
description: Repurpose the house telephone cabling, move the ASUS router to the garage, and deliver tested gigabit Ethernet around the house.
published: true
date: 2026-09-10T11:10:59.900Z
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

The original plan was relatively innocent: relocate the main ASUS router to the garage and improve wired connectivity to the office, lounge, spare room, and other useful locations around the house.

Then somebody noticed that the retired telephone cabling might actually be Cat5.

This discovery immediately upgraded the project from “move router” to “apparently the house has been hiding structured Ethernet infrastructure from us.”

The old telephone service had already been disconnected, and inspection showed multiple Cat5 runs converging at the roof-space telephone junction subsequently known as **Spaghetti Junction**.

The objective therefore expanded to:

- relocate the main router to the garage;
- repurpose suitable telephone Cat5 runs as Ethernet;
- provide dedicated gigabit feeds to useful rooms;
- terminate and organise the cabling properly;
- test every converted run rather than relying on optimism and interpretive cable unplugging.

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
- Cable tester, promoted to essential investigative equipment
- One sandwich press, deliberately left without a network interface

## Act I: Spaghetti Junction

The original roof-space telephone junction contained several Cat5 cables converging in a configuration technically described as:

> “All the cables are here, but none of them have introduced themselves.”

Investigation confirmed two separate Cat5 runs between the central cabling location and the office.

That was the key discovery.

One run could carry the fibre ONT connection to the ASUS router after it was moved to the garage, while the second could carry LAN connectivity back toward the office.

This allowed the router to move without sacrificing the office’s wired connection.

The remaining suitable telephone runs could then be repurposed as structured Ethernet.

A 12-port keystone patch panel was installed so the converted and reserve runs could be identified, tested, patched, and maintained without restoring Spaghetti Junction to its previous natural habitat.

The dining/kitchen telephone line was deliberately left alone.

The Committee found no credible operational requirement for a network-enabled sandwich press.

Reese's previous application for the position was noted and rejected.

## Act II: T568A and the Green-Pair Incident

The reused cabling and new keystone terminations were wired using **T568A**.

T568A remains entirely capable of gigabit Ethernet provided both ends agree on which colour goes where.

During commissioning, one run failed cable testing because pins 1 and 2 were reversed.

The fault was traced to an incorrectly punched green pair.

The affected keystone was repunched and tested again.

Final result:

```text
1 2 3 4 5 6 7 8
```

All eight conductors passed in sequence.

This remains one of the most emotionally satisfying outputs produced by any diagnostic device in the homelab.

The cable tester also replaced the previous cable-identification methodology of unplugging random switch ports and observing which part of the house became annoyed.

This represented substantial progress in both network engineering and domestic diplomacy.

## Act III: Ethernet Everywhere

The resulting physical topology became:

```text
Internet
   |
  ONT
   |
   | repurposed Cat5
   | ONT -> router WAN
   |
Main ASUS router
      Garage
   |
   +-- patch panel -> office -> Office Switch
   |
   +-- patch panel -> lounge -> Lounge Switch
   |
   +-- patch panel -> spare room -> Spare Room Switch
   |
   +-- patch panel -> other useful / reserve runs
   |
   +-- AiMesh
```

The main ASUS router was successfully relocated to the garage.

A repurposed Cat5 run carries the ONT connection to the router WAN side, while LAN connectivity is distributed back through the structured cabling and patch-panel arrangement.

The office, lounge, and spare room each gained dedicated gigabit connectivity with local switching for their respective devices.

The previously retired AIRPHO AR-GS105 5-port gigabit switch was recalled from storage and returned to active service, once again validating the long-standing infrastructure policy of:

> Never throw out perfectly functional networking hardware because Future Daniel may suddenly need it.

AiMesh remained in service for wireless coverage.

One mesh node was subsequently repositioned to the office to better suit the new physical network layout.

## Commissioning Results

### Reese Ethernet Link

| Property | Result |
|---|---|
| Interface | `enp1s0f0` |
| Negotiated speed | 1000 Mb/s |
| Duplex | Full |
| Auto-negotiation | On |
| Link detected | Yes |

Reese successfully negotiated full-duplex gigabit Ethernet.

### Reese to Router Latency

Testing against the router at `192.168.50.1` showed:

- 0% packet loss
- approximately 0.67 ms average latency during commissioning

### BEASTPC to Reese Throughput

`iperf3` testing produced approximately:

| Direction | Sender | Receiver | Retransmissions |
|---|---:|---:|---:|
| Forward | 820 Mbps | 818 Mbps | — |
| Reverse | 855 Mbps | 848 Mbps | 0 reported by sender |

The wired path was therefore behaving as expected for gigabit Ethernet under real-world conditions.

### BEASTPC Internet Performance

Post-migration internet testing recorded approximately:

| Metric | Result |
|---|---:|
| Ping | 4 ms |
| Download | 942.37 Mbps |
| Upload | 519.17 Mbps |

Daniel's formal commissioning assessment was:

> “I'm not complaining at that.”

## Follow-up Network Investigation: The R4 Chooses the Wrong Radio

After Ethernet Everywhere was completed, the changed network topology exposed a separate wireless issue involving the Arduino UNO R4 WiFi used by **Operation Cupboard Wind Tunnel**.

The Arduino was **not part of the Ethernet installation**.

It merely wandered into the post-operation investigation because apparently no infrastructure project is permitted to finish quietly.

The R4 was found attached to a relatively weak AiMesh radio at approximately -75 to -76 dBm despite a stronger access point being available.

Temporary diagnostic firmware was used to inspect the radios advertising the relevant 2.4 GHz SSID.

The garage router produced the strongest observed signal at the Arduino's location.

The R4 was therefore associated with the garage router instead.

Active Wi-Fi scanning was removed from the production firmware after testing because the scan itself could temporarily disturb the Arduino's existing wireless association.

Production telemetry retained passive BSSID and RSSI reporting, providing useful diagnostics without asking the controller to wander around inspecting the neighbourhood.

## Follow-up Network Investigation: Which ASUS Checkbox Is Eating mDNS?

The topology change also helped expose a separate Wi-Fi-to-wired multicast discovery problem.

BEASTPC could successfully reach the Arduino by normal IP networking.

From Ethernet it could:

- ping the R4;
- access the Arduino HTTP API;
- communicate using ordinary unicast traffic.

Arduino IDE nevertheless failed to discover the R4's OTA network service.

Enabling Wi-Fi on BEASTPC caused the Arduino to appear.

That distinction was important.

Normal IP connectivity was working.

**Multicast discovery between the wireless and wired portions of the network was not.**

Investigation ruled out several possibilities before attention turned to the ASUS wireless configuration.

AP Isolation was already disabled.

ASUS **IGMP Snooping** was enabled.

IGMP Snooping was temporarily disabled and Arduino OTA discovery immediately began working across the Wi-Fi-to-Ethernet path.

The evidence therefore pointed to IGMP Snooping interfering with local mDNS discovery in this particular topology.

It remained disabled after successful testing.

Thus, after approximately 942 Mbps internet networking worked perfectly, the final networking adversary turned out to be a tiny multicast packet attempting to inform a wired computer that an Arduino existed.

As tradition requires.

## Outcome

Operation Ethernet Everywhere successfully delivered:

- the ASUS router relocated to the garage;
- the fibre ONT connected to the relocated router using repurposed Cat5;
- router LAN distributed through the existing house cabling;
- dedicated gigabit feeds to the office, lounge, and spare room;
- local gigabit switching where required;
- a 12-port keystone patch panel organising converted and reserve runs;
- continued AiMesh wireless coverage;
- verified eight-conductor Ethernet terminations;
- full-duplex gigabit negotiation on Reese;
- strong LAN throughput;
- near-gigabit internet download performance.

The house therefore moved from an increasingly improvised Ethernet arrangement to proper wired gigabit distribution.

A later follow-up investigation involving the Arduino UNO R4 WiFi from Operation Cupboard Wind Tunnel revealed two network-side effects associated with the changed topology: poor AiMesh association and broken Wi-Fi-to-wired mDNS discovery.

Those issues were diagnosed separately.

The R4 was moved to the stronger garage router association, and ASUS IGMP Snooping was disabled after testing demonstrated that it was interfering with mDNS discovery.

For the avoidance of future Library confusion:

> **The Arduino participated in post-operation network troubleshooting. It did not install Ethernet, terminate Cat5, pull cable, punch keystones, move the router, or otherwise assist with Operation Ethernet Everywhere.**

The defendant is acquitted.

## Casualties

- One incorrectly punched green pair
- The telephone career of several Cat5 cables
- Spaghetti Junction's plausible deniability
- ASUS IGMP Snooping, during the subsequent mDNS investigation
- The idea that this was merely a router relocation
- Reese's outstanding application to become a sandwich press

## Lessons for Future Daniel

- Old telephone cabling may secretly be Ethernet wearing a fake moustache.
- T568A works perfectly well when both ends agree.
- A cable tester is invaluable for fault-finding and cable identification.
- Keeping spare gigabit networking hardware eventually pays off.
- `1 2 3 4 5 6 7 8` remains an exceptionally satisfying sequence.
- A successful ping does not prove multicast discovery is healthy.
- mDNS behaviour can be affected by wireless multicast configuration.
- ASUS IGMP Snooping can interfere with discovery in some network arrangements.
- Active Wi-Fi scans may disrupt an embedded device's existing association.
- Passive telemetry is preferable where it provides enough diagnostic evidence.
- “Come to think of it...” remains a dangerous phrase during homelab projects.
- The sandwich press still does not require Ethernet.
- An Arduino troubleshooting a network after installation does not mean the Arduino installed the network.

## Committee Findings

### Root

> “We moved one router.”

### Finch

> “You installed a patch panel, converted the phone system, deployed three switches, repunched a keystone, changed the mesh, and somehow ended up interrogating multicast afterwards.”

### Root

> “Yes. The router is now in the garage.”

### Reese

> “I have full-duplex gigabit Ethernet and remain unavailable for sandwich-press duties.”

### Network Investigations

> “The large packets were innocent. Check which ASUS checkbox is eating mDNS.”

### Arduino UNO R4 WiFi

> “For the record, I did not pull the cables.”

Motion carried unanimously.

## Final Verdict

**Operation Ethernet Everywhere All at Gigabit: COMPLETED.**

The primary operation was accepted after successful verification of:

- gigabit Ethernet negotiation;
- low-latency router connectivity;
- strong host-to-host throughput;
- near-gigabit internet performance;
- correct eight-conductor cable termination;
- stable structured distribution through the repurposed house cabling.

Subsequent Arduino networking investigations are retained here because they were consequences discovered after the topology changed, but they are explicitly classified as **follow-up network troubleshooting**, not part of the physical Ethernet deployment.

**Threat Level Blue Cable has been reduced to Threat Level Neatly Labelled Patch Lead.**

## Related Documentation

- [Network Map](/Infrastructure/Network-Map)
- [Operation Cupboard Wind Tunnel](/Operations/Operation-cupboard-wind-tunnel)
- [Operation Is Reese Being Slowly Baked?](/Operations/Operation-is-Reese-being-slowly-baked)
- [Operation The Router Has Decided Who Deserves Bandwidth](/Operations/Operation-the-router-has-decided-who-deserves-bandwidth)
- [Operation Archive](/Operations/Operation-Archive)

---

## Post-Credits Scene

### Guardians of the Gigabit

Featuring AdGuard, VLANs, multicast packets, and networking decisions nobody technically needed to make.