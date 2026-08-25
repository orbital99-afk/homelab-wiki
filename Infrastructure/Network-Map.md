---
title: Network Map
description: Physical and logical map of the homelab network and remote-access paths.
published: true
date: 2026-07-15T00:00:00.000Z
tags:
editor: markdown
dateCreated: 2026-07-15T00:00:00.000Z
---

# Network Map

## Physical Layout

The ASUS TUF-AX5400 is the primary router and now lives in the garage. A repurposed Cat5 telephone run carries the ONT connection to the router WAN, while router LAN feeds the house cabling through a 12-port keystone patch panel. The office, lounge, and spare room each receive a dedicated gigabit feed and use a small local switch for device distribution. Other useful or reserve runs terminate at the patch panel.

ZenWiFi XD4 access points remain in use for AiMesh coverage, with one node relocated to the office after the router move.

Unmanaged gigabit switches provide local Ethernet distribution in:

- Office
- Lounge
- Spare room

The retired telephone cabling was terminated using T568A and verified with a cable tester. The completed work and commissioning results are recorded in [Operation Ethernet Everywhere All at Gigabit](/Operations/Operation-ethernet-everywhere-all-at-gigabit).

Reese, the 2012 Mac mini and primary application host, lives in the garage cupboard. Fusco is the Synology NAS and provides storage and media shares to Reese. ASUS IGMP Snooping is disabled because it interfered with Wi-Fi-to-wired mDNS discovery in the current topology.

## Logical Layout

```text
Internet
   |
  ONT
   |
   | repurposed Cat5 run
   |
ASUS TUF-AX5400 (garage)
   |
   +-- patch panel -> office feed -> office switch
   +-- patch panel -> lounge feed -> lounge switch
   +-- patch panel -> spare-room feed -> spare-room switch
   +-- patch panel -> other useful / reserve runs
   +-- AiMesh nodes
   +-- The Safe (core homelab cabinet)
          |
          +-- Reese (applications/Docker)
          +-- Root Jr (local AI/compute)
          +-- Fusco (storage)
          +-- Bear (UPS)
```

Elias (Tailscale) provides private remote access for authorised devices. It is the preferred route into the homelab; do not expose a service publicly merely because typing a VPN command felt inconvenient.

## Naming and Reverse Proxy Goal

The friendly-name and reverse-proxy goal is to reach services with memorable local names rather than ports, including:

- `grafana.reese`
- `sonarr.reese`
- `seer.reese`

Treat these as target names until DNS and reverse-proxy configuration confirm they are live. Record addresses, certificates, and exceptions here when implemented.
