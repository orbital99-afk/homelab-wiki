---
title: Operation Archive
description: Central register of documented, recovered, planned, and possibly fabricated homelab operations.
published: true
date: 2026-09-10T09:57:39.196Z
tags:
editor: markdown
dateCreated: 2026-07-15T00:00:00.000Z
---

# Operation Archive

The Operation Archive is the central lifecycle register for missions undertaken, proposed, remembered, or confidently mentioned by somebody who then failed to write the page. Reconcile conflicts using **reality/current evidence > canonical technical operation page > Operation Archive > secondary indexes**. Update this register when stronger evidence establishes a different status; an old register entry must not override that evidence.

> **Archive note:** Some entries were recovered from memory and old chat fragments. Treat them as leads until properly filed.

> **Technical record note:** The technical record is authoritative. The Committee dialogue is also authoritative, but for entirely different reasons.

Newly recovered fragments belong in the [Recovered Operations Inbox](/Operations/Recovered-Operations-Inbox). When enough evidence exists to create a dedicated record, start with the [Operation Template](/Operations/Templates/Operation-Template).

Statuses describe the evidence currently held by The Library, not necessarily the state of every underlying service. Where the archive knows only a name, it says so. Root has been asked not to improvise the missing incident report. Operation pages provide the technical and historical evidence used to maintain this register. A reconstruction that merely repeats an archive entry is not independent confirmation of that entry.

## Documented Operations

These operations have a dedicated page or case file containing useful evidence.

| Operation | Status | System / Area | Summary | Needs Page? |
|---|---|---|---|---|
| [Operation Ethernet Everywhere All at Gigabit](/Operations/Operation-ethernet-everywhere-all-at-gigabit) | Completed | Physical network and house cabling | Repurposed retired telephone Cat5, moved the main router to the garage, delivered dedicated gigabit feeds, and resolved a Wi-Fi-to-wired mDNS failure caused by IGMP Snooping. | No |
| [Operation Cupboard Wind Tunnel](/Operations/Operation-cupboard-wind-tunnel) | Completed | Cupboard cooling and environmental control | Built and installed proportional, failsafe cupboard cooling around an Arduino UNO R4 WiFi fan controller, with temperature telemetry and later Wi-Fi reliability follow-up. | No |
| [Operation Bring Root Inside The Machine](/Operations/Operation-bring-root-inside-the-machine) | Completed | Root Jr commissioning and deployment | Commissioned Root Jr, a Mac mini M4 Pro with 48 GB unified memory, as a local AI system and additional homelab compute platform with Tailscale integration, health tooling, and UPS monitoring. | No |
| [Operation Copycat Deluge](/Seedbox/Operation-Copycat-Deluge) | Completed | Seedbox and media acquisition | Evaluated Deluge alongside the existing rTorrent workflow and completed category-aware export automation testing. | No |
| [Operation Is Reese Being Slowly Baked?](/Operations/Operation-is-Reese-being-slowly-baked) | Completed | Reese and cupboard environment | Investigated Reese's thermal conditions and established ongoing environmental monitoring. Monitoring continues. | No |
| [Operation The Fan Was Fine, Ubuntu Was Just Vibes](/Operations/Operation-the-fan-was-fine-ubuntu-was-just-vibes) | Completed | Reese thermal management | Reopened the thermal investigation after CPU temperatures exceeded 100°C, identified the missing Apple-specific fan-control layer under Ubuntu, and restored stable temperatures with macfanctld. | No |
| [Operation The Router Has Decided Who Deserves Bandwidth](/Operations/Operation-the-router-has-decided-who-deserves-bandwidth) | Completed | Router QoS and network performance | Documented the QoS incident where enabling the feature reduced throughput and disabling it restored performance, with the router becoming an overworked packet bureaucracy. | No |
| [Operation Spinny Rust Prison Break](/Operations/Operation-spinny-rust-prison-break) | Completed | Reese storage and migration | Retired Reese's old spinning disk and enabled the SSD-era migration work that followed. | No |
| [Operation Build The Library](/Operations/Build-the-library) | Completed | The Library | Established Wiki.js and PostgreSQL on Reese as the homelab documentation system. | No |
| [Operation Electrons Are A Privilege, Not A Right](/Operations/Operation-electrons-are-a-privilege-not-a-right) | Completed | Bear and power monitoring | Connected Bear to Reese through NUT and integrated UPS health with Prometheus, Grafana, HealthMonitor, and ntfy. | No |
| [Operation Morning Existential Crisis Report](/Operations/Operation-morning-existential-crisis-report) | Completed | HealthMonitor and daily reporting | Created the automated daily homelab health report, corrected its cron path, and added ZIP retention, email, and ntfy delivery. | No |
| [Operation Creepy Van Network](/Operations/Operation-creepy-van-network) | Completed | Tailscale and remote access | Established secure tailnet access and MagicDNS without public exposure; VPN-on-Demand testing and broader friendly-name integration remain planned as follow-up. | No |
| [Operation No More Colon Crimes](/Operations/Operation-no-more-colon-crimes) | Active | Friendly service naming | Established the documented DNS-plus-reverse-proxy model for replacing routine host-and-port navigation; the foundation is complete, while implementation and validation remain active. | No |
| [Operation Reception Desk](/Operations/Operation-reception-desk) | Active | Caddy and service routing | Established Caddy's intended reception role and separated DNS, Tailscale transport, and hostname-based backend routing; the foundation is complete, while deployment and per-route validation remain active or planned. | No |
| [Operation Fusco, Open The Damn Door](/Operations/Operation-fusco-open-the-damn-door) | Completed | Fusco storage and SMB mounts | Configured reliable CIFS mounts on Reese so Plex, the Arr stack, backups, and other services could use consistent storage paths. | No |
| [Operation Preventative Existential Crisis](/Operations/Operation-preventative-existential-crisis) | Completed | Weekly homelab maintenance | Established the recurring review of updates, containers, storage, Bear, backups, notifications, and core service health. The operation is recurring. | No |
| [Operation Why Is My 1080p Radarr Hoarding 4K Movies](/Operations/Operation-why-is-my-1080p-radarr-hoarding-4k-movies) | Completed | Media request routing and Radarr quality profiles | Documented the Seerr request override that routed a movie into Radarr1080 with an Ultra-HD profile and required reassignment to Radarr4K. | No |
| [Operation One Does Not Simply Migrate Plex](/Operations/Operation-one-does-not-simply-migrate-plex) | Completed | Plex migration from Fusco to Reese | Documented the migration of Plex to Reese, including preparation, backups, path and mount checks, validation, and the unexpectedly easy handover. | No |
| [Operation I Swear We Automated This](/Operations/Operation-i-swear-we-automated-this) | Completed | Monitoring stack persistence and automation | Documented the move from manually started monitoring components to persistent systemd-managed services, with reboot validation and recurring automation lessons. | No |
| [Operation: The Thirty-Six-Hour Goal That Was Scored, Rescinded, Scored Again, and Eventually Entered Library Folklore](/Operations/Operation-the-thirty-six-hour-goal) | Completed | Backups and HealthMonitor | Replaced a roughly 36,000-file, 19GB off-site sync with one approximately 1.2GB weekly archive, added truthful HealthMonitor reporting, and survived a thirty-six-hour goal review; the goal stands. | No |
| [Operation Copycat: The Whitespace Assassin & The Rain Dance Tunnel](/Case-files/Whitespace) | Completed | Seedbox automation | Resolved case file investigating whitespace and script behaviour encountered during Operation Copycat Deluge. | No |

## Recovered From Memory

These names survive in overview pages, Ancient Texts, or operation references. The linked stubs preserve historically recorded completion, but original dates, procedures, and independent validation remain unrecovered. A stub existing does not mean reconstruction is finished.

| Operation | Status | System / Area | Summary | Needs Page? |
|---|---|---|---|---|
| [Operation SSD Rebirth](/Operations/Operation-ssd-rebirth) | Completed | Reese storage | Reconstructed evidence stub for follow-on work enabled by Spinny Rust Prison Break; exact dates and procedure remain unrecovered. | No |
| [Operation Get In Loser, We're Migrating](/Operations/Operation-get-in-loser-were-migrating) | Completed | Reese migration | Reconstructed evidence stub for the historical Reese migration; exact scope, dates, and procedure remain unrecovered. | No |
| Operation DNS Shenanigans | Referenced | DNS and network | Recovered operation name; no reliable incident details are established. | Yes |

## Historical Aliases

- **Operation One Does Not Simply Move Plex** is an alias of [Operation One Does Not Simply Migrate Plex](/Operations/Operation-one-does-not-simply-migrate-plex). Count the canonical operation once.

## Referenced But Not Yet Filed

These operations have useful context elsewhere in The Library but still deserve their own page.

| Operation | Status | System / Area | Summary | Needs Page? |
|---|---|---|---|---|
| Operation Environmental Reconnaissance | Referenced | Reese and cupboard environment | Named as a follow-on to the completed baking investigation for long-term monitoring, seasonal analysis, trends, alerting, and possible automated cooling. A later thermal record says the dedicated page is pending, but no independent record establishes current activity or a completed outcome; reconstruction remains required. | Yes |

## Future Operations

These are candidates from the Future Projects desk. Finch has not necessarily signed the paperwork, and operation names may still be pending.

| Operation | Status | System / Area | Summary | Needs Page? |
|---|---|---|---|---|
| Future Plex Migration | Planned | Plex and media services | Proposed plan for the next Plex migration before any service or path is moved. | Yes, when approved |
| Smart Cupboard Cooling | Planned | Reese and cupboard environment | Proposed expansion of the proportional, failsafe cooling and telemetry already installed by Operation Cupboard Wind Tunnel; define additional control, coverage, or seasonal-analysis work before approval. | Yes, when approved |
| Local AI Expansion | Planned | Local compute and assistance | Proposed evaluation of additional local AI capability without pretending Reese has infinite resources. | Yes, when approved |
| Additional Monitoring | Planned | Monitoring | Proposed extension of useful coverage where a clear signal, response, and owner exist. More graphs alone do not constitute preparedness. | Yes, when approved |

## Possible Committee Fabrications

These names currently exist as title cards inside practical runbooks. They are valid canon-adjacent labels, but there is no evidence that Finch opened a formal operation file.

| Operation | Status | System / Area | Summary | Needs Page? |
|---|---|---|---|---|
| [Operation Aluminium Crab Down](/Operations/Disaster-Recovery-Reese-Dies) | Referenced | Reese disaster recovery | Emergency runbook title for a recovery plan to rebuild Reese from backup on replacement hardware. | No; use the runbook |

---

If an operation gains real work, evidence, or consequences, give it a page and move it to the correct section. If it gains only a better joke, the Committee will hear the proposal after lunch.
