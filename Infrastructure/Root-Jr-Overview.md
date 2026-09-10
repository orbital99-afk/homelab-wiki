---
title: Root Jr Overview
description: Current operational state of Root Jr, the local AI and additional compute system in the homelab.
published: true
date: 2026-09-10T11:10:59.900Z
tags: root-jr, infrastructure, ai, operations
editor: markdown
dateCreated: 2026-08-25T00:00:00.000Z
---

# Root Jr Overview

## Identity

Root Jr is the homelab's dedicated local AI and experimentation system.

> **Documentation reconciliation, 10 September 2026:** The current canonical commissioning record identifies health on port 8787 and the read-only Root Library API on port 8788. The port references below have been aligned with that record; no new runtime verification is claimed.

## Last verified

2026-08-25

This current-state summary is based on the commissioning record for Operation Bring Root Inside The Machine and the current known state during the 2026-08-25 reconstruction pass. It is not a claim that the repository independently verifies live system configuration.

## Hardware

- Mac mini M4 Pro
- Apple M4 Pro processor
- 48 GB unified memory
- 512 GB internal SSD
- macOS host operating system

## Physical Location

The Safe, the 12U core homelab cabinet in the lounge.

## Current Role

### Primary role

- Local AI and experimentation
- Local model runtime and completion capability
- Dedicated compute for homelab experimentation and AI workflows

### Secondary role

- Additional homelab compute with future resilience potential
- Complementary system to Reese rather than replacement

## Relationship to Existing Systems

### Reese

Reese remains the primary Docker and application host. Root Jr is complementary and intended to extend local compute and AI capability without displacing Reese's existing role.

### Fusco

Fusco remains the storage system. Root Jr is not a storage replacement and does not hold the storage responsibilities of Fusco.

## Networking and Access

### Network connectivity

- Normal homelab network connectivity
- Tailscale / Elias private network integration
- SSH / Remote Login enabled
- macOS Screen Sharing / Apple Remote Desktop enabled

### Library access

- Read-only access to Library documentation
- No write access implied or granted

## Operating Environment

### Local AI runtime

- Local AI runtime and completion capability operational
- Root Jr chat/local-AI environment established and accessible

### Service persistence

- launchAgent-based service persistence configured
- root-health tooling and tracking active
- heartbeat tooling active

## Health and Monitoring

### root-health

- root-health tooling present
- API available on port 8787

### UPS Guardian

- UPS Guardian deployed to monitor Bear through Reese/NUT
- Protection logic is in dry-run / automatic shutdown disabled
- Automatic UPS-triggered shutdown is not currently enabled

## Operational Boundaries

The following are not current deployed capabilities:

- Home Assistant
- Scrypted
- Homebridge
- SSD Safari or external NVMe expansion
- 2.5 GbE upgrade
- HA / failover configuration
- unrestricted Library write access
- automatic UPS shutdown logic enabled

The system is intentionally bounded to current known capabilities and does not claim broader automation or failover responsibilities.

## Current Deployed Capabilities

- Mac mini M4 Pro hardware commissioned and present
- macOS host operating system
- Tailscale/Elias connectivity
- SSH / Remote Login and Screen Sharing access
- Local AI runtime / Root Jr chat environment
- root-health status reporting
- heartbeat monitoring
- launchAgent service persistence
- Bear UPS state monitoring through Reese/NUT
- read-only Library access

## Explicitly Planned or Not Deployed

- Home Assistant integration
- Scrypted media control framework
- Homebridge smart home bridge
- broader Digital Butler functionality
- SSD Safari / external NVMe expansion
- 2.5 GbE network upgrade
- automatic failover / HA implementation

These remain future or uncommitted work and are not represented as active deployment here.

## Recovery and Verification Notes

This overview reflects the current known state established during the 2026-08-22 commissioning and the 2026-08-25 documentary reconstruction pass. It does not claim independent live verification beyond the recorded commissioning observations, which include:

- hardware configuration
- Tailscale connectivity
- local AI runtime capability
- root-health API availability on port 8787
- heartbeat status reporting
- UPS Guardian monitoring and dry-run state
- Bear monitoring through Reese/NUT
- read-only Library access

## Related Documentation

- [Canon](/Canon) — identity and codename references
- [Operation Bring Root Inside The Machine](/Operations/Operation-bring-root-inside-the-machine) — historical commissioning record for Root Jr
- [Infrastructure](/Infrastructure) — infrastructure index and overview pages
- [Service Catalogue](/Infrastructure/Service-Catalogue) — current service inventory
- [Network Map](/Infrastructure/Network-Map) — topology and homelab layout
- [Monitoring](/Infrastructure/Monitoring) — monitoring and telemetry documentation
- [Library Status](/Library-Status) — current project and reconstruction state
