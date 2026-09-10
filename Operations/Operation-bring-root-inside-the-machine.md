---
title: Operation Bring Root Inside The Machine
description: Commission Root Jr, a Mac mini M4 Pro, as a local AI system and additional homelab compute platform.
published: true
date: 2026-09-10T11:10:59.900Z
tags: commissioning, ai, root-jr
editor: markdown
dateCreated: 2026-08-25T00:00:00.000Z
---

# Operation Bring Root Inside The Machine

> **Historical note:** This page records Root Jr's commissioning on 2026-08-22 under the canonical title **Operation Bring Root Inside The Machine**.
>
> The operation name was recovered during earlier Library reconstruction without enough surviving technical context to prove that the original fragment referred specifically to this commissioning event. It was subsequently adopted as the canonical title.
>
> This page therefore represents a reconstruction and canon decision, not proof that the recovered historical fragment originally described the commissioning itself.
>
> **Security note:** Passwords, tokens, private keys, API credentials, and other sensitive secrets do not belong in operation documentation.

## Status

**Completed**

## Operation Date

2026-08-22

## Completed

2026-08-22

## Recurring

No

## Follow-up

Further work was intentionally left outside the commissioning operation, including broader Digital Butler functionality, additional smart-home integration, external storage expansion, faster networking, and expanded telemetry.

Those later changes should be documented in the current Root Jr infrastructure documentation or receive their own operation pages rather than being retroactively folded into this commissioning snapshot.

## Mission Brief

Commission **Root Jr** as a local AI system and additional homelab compute platform.

Root Jr entered service as a **Mac mini M4 Pro** with:

- Apple M4 Pro processor
- 48 GB unified memory
- 512 GB internal SSD
- macOS

The primary objective was to introduce useful local AI capability into the homelab while also gaining another substantial compute resource for experimentation and future resilience.

Root Jr was not intended to replace Reese.

**Reese remained the primary Docker and application host.**

**Fusco remained responsible for storage.**

Root Jr joined the existing architecture as an additional system with a deliberately separate role.

## Systems Involved

### Hardware

- Mac mini M4 Pro
- Apple M4 Pro processor
- 48 GB unified memory
- 512 GB internal SSD
- macOS host operating system

### Networking and Remote Access

- Tailscale / Elias private-network integration
- SSH / Remote Login
- macOS Screen Sharing / Apple Remote Desktop
- Local network access for AI services, health reporting, and homelab integration

### Local AI and Runtime

- Local large-language-model runtime
- Root Jr local AI/chat environment
- Local inference and completion capability
- Read-only access to Library information

### Health and Monitoring

- `root-health` tooling
- `root-health-api` on port **8787**
- heartbeat and status reporting
- UPS Guardian
- Bear monitoring through Reese and NUT
- LaunchAgent-based service persistence through `root-deployment`

### Library Access

Root Jr's Library access is deliberately read-only.

The health API and Library API are separate services:

| Service | Port | Purpose |
|---|---:|---|
| `root-health-api` | **8787** | Root Jr health and operational status |
| Root Library API | **8788** | Read-only Library access |

This distinction is important because the two services have occasionally been confused in historical documentation.

### Storage

At commissioning:

- the internal 512 GB SSD held macOS, local AI software, and model/runtime data.

Later external-storage expansion is not part of this commissioning event and belongs in current Root Jr documentation.

## The Problem

Before Root Jr arrived, the homelab already had substantial containerised infrastructure running on Reese along with monitoring, automation, storage, networking, and supporting services.

What it did not have was a dedicated local AI platform with enough compute and unified memory to make local inference genuinely useful.

External AI services remained valuable, but relying entirely on them meant local experimentation still depended on:

- internet availability;
- external service availability;
- network latency;
- remote inference;
- external service limitations.

The objective was therefore not simply to add another computer.

The objective was to establish **local AI as a first-class homelab capability**.

Additional compute capacity and potential resilience were useful secondary benefits, but they were not the primary reason Root Jr was commissioned.

## Commissioning

Root Jr was commissioned on **2026-08-22**.

The following items represent the configuration and work directly associated with that commissioning pass.

### Hardware Verification

The installed system was confirmed as:

- Mac mini M4 Pro
- Apple M4 Pro processor
- 48 GB unified memory
- 512 GB internal SSD
- macOS host operating system

### Operating System and Access

macOS was retained as the host operating system.

Remote-management capability was established through:

- SSH / Remote Login;
- macOS Screen Sharing;
- Apple Remote Desktop.

This provided both command-line and graphical access without requiring Root Jr to operate as a permanently locally-attended machine.

### Network Integration

Tailscale was installed and configured.

Root Jr joined the homelab's private Tailscale environment — **Elias** — providing secure private-network access without exposing management services directly to the public internet.

Connectivity was tested and confirmed operational.

### Local AI Capability

The commissioning established working local AI functionality.

Root Jr could:

- host a local model runtime;
- perform local inference and completion tasks;
- provide a usable local AI/chat environment;
- access Library information through a deliberately read-only integration.

The purpose was not to immediately deploy every possible AI framework available on the internet.

It was to establish a stable platform on which those experiments could later occur without turning commissioning day into **Operation Install Absolutely Everything**.

### Health and Monitoring Tooling

Operational health tooling was installed alongside the AI environment.

This included:

- `root-health` status collection;
- `root-health-api` listening on port **8787**;
- heartbeat reporting;
- UPS Guardian;
- Bear UPS monitoring through Reese/NUT;
- persistent LaunchAgent-based service management.

UPS Guardian was initially deployed with protective shutdown behaviour operating in **dry-run mode**.

Automatic shutdown was intentionally not enabled during the commissioning phase.

This allowed the monitoring and decision logic to be tested without giving a brand-new service immediate authority to turn off the machine.

### Library Integration

Root Jr was given read-only access to homelab documentation.

That boundary was intentional.

Root Jr could use Library information for context and reasoning without receiving general editorial authority over the Library itself.

The read-only Library service is separate from Root Jr's health endpoint.

For current service identification:

- **8787 = Root Jr health API**
- **8788 = Root Library read-only API**

### Service Management

The `root-deployment` components were configured to provide persistent service management through macOS LaunchAgents.

This allowed core Root Jr support services to survive normal login/session changes and restart automatically where appropriate.

The commissioning established the basic service-management pattern used for later Root Jr tooling.

## Validation

The commissioning pass confirmed:

- Mac mini M4 Pro hardware configuration;
- 48 GB unified memory;
- 512 GB internal storage;
- macOS operating system;
- SSH / Remote Login;
- Screen Sharing / Apple Remote Desktop;
- Tailscale / Elias connectivity;
- functioning local AI inference;
- functioning Root Jr chat/local-AI environment;
- `root-health-api` responding on port **8787**;
- heartbeat/status reporting;
- UPS Guardian monitoring and dry-run protection logic;
- Bear visibility through Reese/NUT;
- read-only Library access;
- persistent service management through LaunchAgents.

Root Jr was therefore considered commissioned and operational.

## What Root Jr Is

Root Jr is:

- a Mac mini M4 Pro;
- an Apple Silicon local compute platform;
- a local AI/model-runtime host;
- part of the homelab infrastructure;
- privately reachable through Tailscale;
- capable of local inference and completion;
- connected to health and monitoring systems;
- aware of Bear's UPS state through the homelab monitoring path;
- able to consume Library information without unrestricted write access;
- additional compute capacity for experimentation and future resilience.

Root Jr complements the rest of the homelab rather than replacing it.

## What Root Jr Is Not

Root Jr is not:

- a replacement for Reese;
- a wholesale migration target for Reese's Docker stack;
- an autonomous homelab administrator;
- an unrestricted writer to the Library;
- automatically entitled to every infrastructure credential;
- evidence that every possible AI framework must immediately be installed;
- Skynet.

At commissioning, Reese remained the primary Docker/application host and Fusco retained its storage responsibilities.

Later additions to Root Jr should not be backdated into this page merely because they eventually became part of the machine.

## Outcome

**Operation Bring Root Inside The Machine succeeded.**

Root Jr entered service as an operational local AI platform and additional homelab compute system.

The operation delivered:

- useful local AI inference;
- an operational local model environment;
- secure remote access through Tailscale;
- SSH and graphical remote management;
- Root Jr health reporting;
- heartbeat monitoring;
- UPS awareness and protective logic;
- persistent service management;
- read-only Library integration;
- substantial additional compute capacity.

Most importantly, this was achieved **without disturbing the existing division of responsibilities**.

Reese remained Reese.

Fusco remained Fusco.

Root Jr became a complementary system rather than a replacement looking for something to conquer.

## Principle

> **The Library remembers. Telemetry observes. The Operator decides.**

That principle became particularly important for Root Jr.

The machine can observe infrastructure state.

It can consume documentation.

It can provide local intelligence.

It can assist with diagnosis and experimentation.

But deeper infrastructure authority remains an explicit decision rather than an accidental side effect of installing an AI runtime.

The commissioning operation established the foundation.

Everything beyond that foundation would be added deliberately.

## Later and Future Work

The commissioning identified several logical directions for later development, including:

- broader Digital Butler functionality;
- additional smart-home integration;
- storage expansion;
- faster host-to-host networking;
- expanded telemetry;
- improved Library tooling;
- higher-capability local models;
- possible resilience or failover experiments.

Some of those items were subsequently implemented after the commissioning date.

They should **not** be rewritten into this historical operation as though they existed on 2026-08-22.

Current capabilities belong in:

- [Root Jr Overview](/Infrastructure/Root-Jr-Overview)

and significant later deployments should receive their own operation documentation where appropriate.

## Casualties

- Approximately NZ$4,400 of budget nominally allocated to “additional compute.”
- The increasingly questionable claim that the homelab was not becoming an AI project.
- Several future projects that suddenly had to compete for attention with the presence of an extremely capable M4 Pro.
- The phrase “we'll just run a small local model” remaining credible for approximately fifteen minutes.

## Lessons for Future Daniel

- Adding compute capacity does not require replacing infrastructure that already works.
- Local AI materially changes what can be experimented with inside the homelab.
- Read-only Library access is a useful security and architectural boundary.
- AI context and AI authority are not the same thing.
- Health monitoring should exist before the machine develops an interesting problem.
- UPS protection logic should be tested before being trusted with actual shutdown authority.
- LaunchAgents provide useful macOS service persistence, but their configuration deserves proper documentation.
- Historical operation pages should remain historical snapshots rather than becoming accidental current-state dashboards.
- Service ports deserve explicit documentation because apparently **8787 and 8788 are close enough to summon Library archaeology several weeks later**.
- Owning a powerful M4 Pro does not create a constitutional requirement to install every AI framework on GitHub.
- The temptation remains considerable.

## Best Quote

> “Root Jr is operational. She is not yet Skynet, and Reese is not being sent to a retirement village.”

## Related Documentation

- [Canon](/Canon) — codename reference and system identities
- [Operation Creepy Van Network](/Operations/Operation-creepy-van-network) — Tailscale and remote-access integration
- [Infrastructure](/Infrastructure) — homelab systems overview
- [Root Jr Overview](/Infrastructure/Root-Jr-Overview) — current Root Jr state and capabilities
- [Service Catalogue](/Infrastructure/Service-Catalogue) — service locations and responsibilities
- [Monitoring](/Infrastructure/Monitoring) — health and telemetry infrastructure
- [Library Status](/Library-Status) — current Library status
- [Future Projects](/Future-Projects) — future and candidate work

---

## Final Verdict

**Operation Bring Root Inside The Machine: COMPLETED.**

Root Jr successfully joined the homelab as a local AI system and additional compute platform.

Reese retained command of the Docker empire.

Fusco retained the disks.

Bear retained responsibility for electrons behaving themselves.

And Root Jr was officially allowed inside the machine.

**Port 8787 reports health. Port 8788 reads the Library. Future Daniel is requested not to swap them again.**