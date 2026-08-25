---
title: Operation Bring Root Inside The Machine
description: Commission Root Jr, a Mac mini M4 Pro, as a local AI system and additional homelab compute platform.
published: true
date: 2026-08-25T00:00:00.000Z
tags: commissioning, ai, root-jr
editor: markdown
dateCreated: 2026-08-25T00:00:00.000Z
---

# Operation Bring Root Inside The Machine

> Note: This page reconstructs Root Jr's 2026-08-22 commissioning under the canonical title Operation Bring Root Inside The Machine. The operation name was recovered without sufficient technical context during earlier Library reconstruction and was later adopted as the canonical title for this commissioning event. This is a reconstruction/canon decision, not evidence that the recovered historical fragment originally described the commissioning itself.

> **Warning:** Do not copy passwords, tokens, private keys, or sensitive credentials into operation pages.

## Status

Completed

## Operation Date

2026-08-22

## Completed

2026-08-22

## Recurring

No

## Follow-up

Planned: Home Assistant, Scrypted, Homebridge, broader Digital Butler functionality, SSD Safari / external NVMe expansion, 2.5 GbE upgrade

## Mission Brief

Commission Root Jr as a local AI system and additional homelab compute platform.

Root Jr is a Mac mini M4 Pro, configured with 48 GB unified memory and 512 GB internal SSD, running macOS. The mission was to bring local AI capability into the homelab and establish a capable additional compute resource for experimentation and future resilience.

This was not a replacement for Reese. This was an addition, and Reese retains its existing role as the primary application and Docker host. Fusco continues to provide storage responsibilities.

## Systems Involved

### Hardware

- Mac mini M4 Pro
- Apple M4 Pro processor
- 48 GB unified memory
- 512 GB internal SSD
- macOS host operating system

### Networking and Remote Access

- Tailscale / Elias private network integration
- SSH / Remote Login
- macOS Screen Sharing / Apple Remote Desktop
- Network connectivity for local AI and telemetry

### Local AI and Runtime

- Local large language model runtime
- Root Jr chat/local-AI environment
- Model inference and completion capability
- Library integration and read-only access

### Health and Monitoring

- root-health tooling and API on port 8788
- heartbeat and status reporting
- UPS Guardian for power-event handling
- Bear UPS monitoring through Reese NUT connection
- launchAgent-based service management via root-deployment

### Storage

- Internal SSD for operating system and local models

## The Problem

The homelab had Docker containerisation and orchestration on Reese, and comprehensive infrastructure monitoring, but it did not have local AI capability accessible within the homelab. Running external AI queries created dependencies on external services and carried latency and availability risks.

The primary goal was local AI and experimentation. Additional compute and possible future resilience were useful benefits, not the primary reason for commissioning Root Jr.

## Commissioning

Root Jr was commissioned on 2026-08-22. The following items reflect the recorded configuration and the commissioning work that was directly evidenced during setup:

### Hardware Verification

- Mac mini M4 Pro with Apple M4 Pro processor documented.
- 48 GB unified memory installed.
- 512 GB internal SSD present.
- macOS host operating system configured.

### Operating System and Access

- macOS retained as the host operating system.
- SSH / Remote Login enabled for command-line access.
- macOS Screen Sharing / Apple Remote Desktop enabled for remote graphical access.
- Access configuration recorded for the commissioning pass.

### Network Integration

- Tailscale client installed and configured for integration with the homelab private network (Elias).
- Tailscale connectivity operational.

### Local AI Capabilities

- Local AI runtime capability installed and operational.
- Model runtime supports inference and completion tasks.
- Root Jr chat/local-AI environment functional and accessible.
- Library integration established with read-only access to homelab documentation.

### Health and Monitoring Tooling

- root-health tooling installed for operational status reporting.
- root-health API operational on port 8788.
- heartbeat tooling installed for continuous availability signalling.
- UPS Guardian deployed for Bear monitoring through Reese/NUT.
- UPS Guardian shutdown protection logic has been tested and currently operates in dry-run.
- Automatic shutdown remains disabled.
- launchAgent-based service management configured via root-deployment project.

### Service Management

- root-deployment project components deployed and operational.
- Service management via launchAgents for persistent availability.
- Monitoring integration with homelab telemetry where applicable.

## Validation

The following commissioning observations were recorded during the setup pass:

- Hardware configuration recorded (M4 Pro, 48 GB RAM, 512 GB SSD, macOS).
- Tailscale integration and access configuration recorded.
- Local AI runtime capability observed and tested.
- root-health API response observed on port 8788.
- heartbeat signal and status reporting observed.
- UPS Guardian monitoring and dry-run protection logic observed.
- Bear UPS monitoring through Reese/NUT observed.
- Library read-only access observed.
- Service persistence through launchAgent management observed.

## What Root Jr Is

Root Jr is:

- A Mac mini M4 Pro with 48 GB unified memory and 512 GB SSD.
- Running macOS as the host operating system.
- Integrated into the homelab through Tailscale for private remote access.
- A local AI/model runtime platform for inference and completion tasks.
- An operational additional compute resource for experimentation, with future resilience potential.
- Part of the homelab infrastructure.
- Connected to homelab monitoring, health tooling, and UPS systems.
- Operating with read-only access to Library documentation.

## What Root Jr Is Not

Root Jr is not:

- A replacement for Reese. Reese remains the primary Docker and application host.
- A migration of Reese Docker services. Container infrastructure remains on Reese unless explicitly migrated.
- An autonomous homelab administrator. Root Jr has read-only Library access by design.
- Home Assistant, Scrypted, or Homebridge (planned future evaluation, not yet deployed).
- An unrestricted infrastructure system. Capabilities and access are deliberately limited.
- SSD Safari / external NVMe expansion (future expansion candidate, not currently deployed).
- A 2.5 GbE network upgrade (future upgrade candidate, not currently deployed).
- Skynet. Root Jr is a local AI platform, not a sentient homelab overlord.

## Outcome

Operation Bring Root Inside The Machine successfully established Root Jr as a commissioned, operational local AI system and additional homelab compute platform.

Root Jr provides:

- Local AI inference and completion capability within the homelab.
- Additional compute resources for resilience and experimentation.
- Tailscale integration for private remote access.
- Health monitoring and UPS integration.
- Read-only access to homelab documentation for contextual AI responses.
- A platform for planned future capabilities such as Home Assistant, Scrypted, or Homebridge.

The operation preserved Reese's role as the primary Docker application host and established Root Jr as a complementary additional system rather than a replacement.

## Principle

The Library remembers. Telemetry observes. The Operator decides.

Root Jr operates with read-only Library access and health/heartbeat reporting. Decisions about deeper integration, failover behaviour, or expanded capabilities remain with the Operator. This commissioning establishes the foundation for future planned work without committing to any of it.

## Planned Future Capabilities

The following have been identified as potential future work but are not currently deployed:

- Home Assistant integration
- Scrypted media control framework
- Homebridge smart home bridge
- Broader Digital Butler functionality
- SSD Safari / external NVMe expansion for additional storage
- 2.5 GbE network upgrade for higher throughput
- Expanded telemetry integrations with homelab monitoring
- Automatic failover or HA (high-availability) configuration

This page is the historical commissioning snapshot for Root Jr. Future capability deployments should be recorded in [Root Jr Overview](/Infrastructure/Root-Jr-Overview) and receive separate operation documentation where appropriate.

## Casualties

- Approximately NZ$4,400 of budget that was allocated to "additional compute" and was absolutely not about building a local AI department in The Safe.
- Several hypothetical future projects that will now need to argue their way onto the priority list against the existence of a very capable M4 Pro.
- The comfortable fiction that the homelab was not going to become increasingly AI-flavoured.

## Lessons for Future Daniel

- A capable additional compute resource creates options without requiring replacement of existing infrastructure.
- Local AI inference capability changes the nature of homelab assistance and automation.
- Read-only Library access is a useful design boundary. It allows systems to be contextually aware without giving them editorial control.
- Health tooling and shutdown protection logic are valuable investments before you actually need them.
- Service persistence through launchAgents is reliable, but configuration is worth documenting for recovery.
- It is possible to have powerful hardware without immediately filling it with every possible AI framework and smart-home integration in the ecosystem.
- That temptation will exist. It is worth resisting long enough to have a plan.

## Best Quote

> "Root Jr is operational. She is not yet Skynet, and Reese is not being sent to a retirement village."

## Related Documentation

- [Canon](/Canon) — codename reference and system identities
- [Operation Creepy Van Network](/Operations/Operation-creepy-van-network) — Root Jr's Tailscale/remote-access integration
- [Infrastructure](/Infrastructure) — homelab systems overview
- [Root Jr Overview](/Infrastructure/Root-Jr-Overview) — current operational state and deployed capabilities
- [Service Catalogue](/Infrastructure/Service-Catalogue) — homelab services and locations
- [Monitoring](/Infrastructure/Monitoring) — monitoring, health, and telemetry infrastructure
- [Library Status](/Library-Status) — current Library and homelab status
- [Future Projects](/Future-Projects) — planned future capabilities
