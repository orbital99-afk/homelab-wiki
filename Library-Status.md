---
title: Library Status
description: Current overview of The Library documentation project, active work, and priority reconstruction targets.
published: true
date: 2026-09-10T09:57:39.195Z
tags:
editor: markdown
dateCreated: 2026-07-16T00:00:00.000Z
---

# Library Status

The Library has grown from a collection of notes into a functioning documentation system for the homelab. It now contains both practical runbooks and the kind of historical record that becomes important after the next reboot.

## Current State

The Library now includes:

- infrastructure pages
- a service catalogue
- runbooks
- an operation archive
- a recovered operation inbox
- the canon
- known goblins
- backup and disaster recovery notes

> **Publication status:** Automatic Git synchronisation with Wiki.js is enabled. GitHub remains the source of truth. The earlier zombie-process issue has been resolved; confirm sync health after publishing changes.

The project is no longer merely accumulating pages. It is also preserving the distinction between what happened, what was attempted, and what remains uncertain.

## Documented Operations

### Active Operations

- [Operation No More Colon Crimes](/Operations/Operation-no-more-colon-crimes) — architecture foundation complete; DNS, routing, and validation ongoing
- [Operation Reception Desk](/Operations/Operation-reception-desk) — architecture foundation complete; deployment and route validation remain active or planned

### Completed Operations

Completed operation pages currently present:

- [Operation Cupboard Wind Tunnel](/Operations/Operation-cupboard-wind-tunnel)
- [Operation Ethernet Everywhere All at Gigabit](/Operations/Operation-ethernet-everywhere-all-at-gigabit)
- [Operation Is Reese Being Slowly Baked?](/Operations/Operation-is-Reese-being-slowly-baked)
- [Operation The Fan Was Fine, Ubuntu Was Just Vibes](/Operations/Operation-the-fan-was-fine-ubuntu-was-just-vibes)
- [Operation The Router Has Decided Who Deserves Bandwidth](/Operations/Operation-the-router-has-decided-who-deserves-bandwidth)
- [Operation Spinny Rust Prison Break](/Operations/Operation-spinny-rust-prison-break)
- [Operation Build The Library](/Operations/Build-the-library)
- [Operation Electrons Are A Privilege, Not A Right](/Operations/Operation-electrons-are-a-privilege-not-a-right)
- [Operation Morning Existential Crisis Report](/Operations/Operation-morning-existential-crisis-report)
- [Operation Creepy Van Network](/Operations/Operation-creepy-van-network)
- [Operation Fusco, Open The Damn Door](/Operations/Operation-fusco-open-the-damn-door)
- [Operation Preventative Existential Crisis](/Operations/Operation-preventative-existential-crisis)
- [Operation Why Is My 1080p Radarr Hoarding 4K Movies](/Operations/Operation-why-is-my-1080p-radarr-hoarding-4k-movies)
- [Operation One Does Not Simply Migrate Plex](/Operations/Operation-one-does-not-simply-migrate-plex)
- [Operation I Swear We Automated This](/Operations/Operation-i-swear-we-automated-this)
- [Operation: The Thirty-Six-Hour Goal That Was Scored, Rescinded, Scored Again, and Eventually Entered Library Folklore](/Operations/Operation-the-thirty-six-hour-goal)
- [Operation Copycat Deluge](/Seedbox/Operation-Copycat-Deluge)
- [Operation Bring Root Inside The Machine](/Operations/Operation-bring-root-inside-the-machine)

## Needs Reconstruction

| Operation | Priority | Evidence Available | Why It Matters | Next Action |
|---|---|---|---|---|
| [Operation SSD Rebirth](/Operations/Operation-ssd-rebirth) | Medium | Reconstruction stub; completion inherited from the historical archive | A page exists, but original dates, procedure, and independent validation remain unrecovered | Recover original evidence; retain the qualified historical completion claim |
| [Operation Get In Loser, We're Migrating](/Operations/Operation-get-in-loser-were-migrating) | Medium | Reconstruction stub; historical migration name survives | Scope and overlap with storage operations remain uncertain | Recover original scope, dates, procedure, and validation before merging records |
| Operation DNS Shenanigans | Medium | Title identified; no dedicated page yet | DNS issues are easy to forget once the immediate problem is gone, which makes them ideal candidates for reconstruction | Collect supporting notes and document the observed behaviour and resolution |
| Operation Environmental Reconnaissance | Medium | Named as a follow-on to Operation Is Reese Being Slowly Baked?; a later thermal record says its dedicated page is pending, but no independent lifecycle record exists | The name may cover long-term monitoring and future environmental investigation, but current activity and any completed outcome are not established | Reconstruct the operation from supporting evidence before assigning a lifecycle state beyond Referenced |

## Active / Planned Work

- Tailscale VPN on Demand testing
- Retire or archive the old Fusco backup after verifying Reese backups
- Improve power-cut DNS resilience for grafana.reese
- Continue operation archaeology

## Critical Runbooks

- [Plex](/Runbooks/Plex)
- [Arr Stack](/Runbooks/Arr-Stack)
- [Monitoring](/Runbooks/Monitoring)
- [Backups](/Runbooks/Backups)
- [Tailscale](/Runbooks/Tailscale)
- [WikiJS](/Runbooks/WikiJS)
- [Disaster Recovery](/Operations/Disaster-Recovery-Reese-Dies)

## Documentation Rules

- GitHub holds the published documentation. Resolve factual conflicts using reality/current evidence > canonical technical operation page > Operation Archive > secondary indexes.
- Wiki.js pulls from GitHub.
- Major operations need both a technical record and a Committee dramatisation.
- Do not store credentials.
- Archive before deleting.
- Unknown details must remain marked unknown.

The Library is now large enough to require documentation about the documentation. This was inevitable.
