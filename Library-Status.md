---
title: Library Status
description: Current overview of The Library documentation project, reconciliation state, outstanding follow-up work, and reconstruction targets.
published: true
date: 2026-09-10T11:10:59.899Z
tags:
editor: markdown
dateCreated: 2026-07-16T00:00:00.000Z
---

# Library Status

## The Documentation About The Documentation

The Library has grown from a collection of notes into a functioning documentation system for the homelab.

It now contains practical runbooks, technical records, operation history, canon, disaster-recovery material, and enough institutional memory to answer increasingly important questions such as:

> “What did we actually do?”

> “Was that finished?”

> “Why does the server cabinet have a floor plan?”

and:

> “Did the Arduino really install Ethernet?”

The answer to the last question is now officially **no**.

## Current State

The Library currently includes:

- infrastructure documentation;
- a service catalogue;
- runbooks;
- the Operation Archive;
- the Recovered Operations Inbox;
- Canon;
- Known Goblins;
- backup and disaster-recovery documentation;
- individual technical Operation records;
- Committee-grade historical commentary;
- enough lore that Future Daniel has at least a fighting chance.

> **Publication status:** Automatic Git synchronisation with Wiki.js is enabled. GitHub remains the published source of truth. The earlier zombie-process issue has been resolved; sync health should still be confirmed after publishing changes.

The Library is no longer merely accumulating pages.

It is now deliberately preserving the distinction between:

- what physically exists;
- what happened;
- what was attempted;
- what is planned;
- what remains uncertain;
- what became canon because somebody made a joke and everybody kept using it.

## Authority Model

Different parts of The Library answer different questions.

### Physical Reality

If documentation disagrees with what the systems are actually doing:

**physical reality wins.**

Documentation must then be corrected.

### Technical Documentation

Canonical technical pages describe implementation and current or historically verified technical state.

They answer:

> “How does this actually work?”

### Operation Archive

The [Operation Archive](/Operations/Operation-Archive) controls **operation lifecycle state**.

It answers:

> “Was this planned, referenced, completed, recovered, or possibly invented during a Committee meeting?”

### Canon

[Canon](/Canon) controls **identity and established lore**.

It answers questions such as:

- Who is Bear?
- What is Finch?
- Is The Safe also The Annex?
- Where does Old Blue live?
- Why is there a premium SSD parking garage on the second floor?

These are legitimate documentation questions now.

### Secondary Indexes

Pages such as this one and `Future-Projects.md` summarise information held elsewhere.

They should follow stronger evidence rather than becoming competing sources of truth.

The reconciliation hierarchy is therefore:

> **reality/current evidence > canonical technical page > Operation Archive > secondary indexes**

Canon remains authoritative specifically for names, identities, and established Estate lore.

## Reconciliation Status

A Library reconciliation pass was performed on **10 September 2026**.

The major lifecycle drift previously identified has been corrected or substantially reduced.

Notable cleanups include:

- Root Jr commissioning is represented in the Operation Archive;
- Operation Cupboard Wind Tunnel is present in the Archive;
- Operation Copycat Deluge is consistently treated as completed;
- recovered-operation stubs are clearly distinguished from fully reconstructed historical records;
- future-project names have been standardised;
- Canon has been expanded and clarified;
- Ethernet Everywhere no longer implies that the Arduino participated in physical Ethernet installation;
- Root Jr's health API and Library API are explicitly distinguished as ports **8787** and **8788** respectively.

The Library is not presumed perfect.

It is merely considerably less haunted.

## Documented Operations

### Completed Operations

Completed documented operations currently include:

- [Operation No More Colon Crimes](/Operations/Operation-no-more-colon-crimes) — local naming rollout completed; resilience follow-up remains separate
- [Operation Reception Desk](/Operations/Operation-reception-desk) — deployed local routes validated on 2 September 2026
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
- [Operation Copycat: The Whitespace Assassin & The Rain Dance Tunnel](/Case-files/Whitespace) — completed case-file investigation associated with Operation Copycat Deluge

The Operation Archive remains the authoritative lifecycle register if this summary ever drifts.

Future Daniel is invited to blame the summary rather than inventing a second reality.

## Needs Reconstruction

These records are known to exist or have enough historical evidence to justify preservation, but they are not considered fully reconstructed.

| Operation | Priority | Evidence Available | Why It Matters | Next Action |
|---|---|---|---|---|
| [Operation SSD Rebirth](/Operations/Operation-ssd-rebirth) | Medium | Reconstruction stub; completion inherited from the historical archive | A page exists, but original dates, procedure, and independent validation remain unrecovered | Recover original evidence; retain the qualified historical completion claim |
| [Operation Get In Loser, We're Migrating](/Operations/Operation-get-in-loser-were-migrating) | Medium | Reconstruction stub; historical migration name survives | Scope and overlap with storage operations remain uncertain | Recover original scope, dates, procedure, and validation before merging records |
| Operation DNS Shenanigans | Medium | Title identified; no dedicated page yet | DNS issues are easy to forget once the immediate problem is gone, making them ideal reconstruction targets | Collect supporting notes and document the observed behaviour and resolution |
| Operation Environmental Reconnaissance | Medium | Named as a follow-on to Operation Is Reese Being Slowly Baked?; later thermal documentation says its dedicated page is pending, but no independent lifecycle record exists | The name may cover long-term monitoring and environmental investigation, but current activity and any completed outcome are not established | Reconstruct from supporting evidence before assigning a lifecycle state beyond Referenced |

A reconstruction stub is not considered independent evidence merely because it confidently repeats something from the Archive.

The Library has been fooled by confidence before.

## Outstanding Follow-up Work

The following items are **not automatically active Operations**.

They are practical follow-up tasks, unresolved maintenance items, or continuing Library work.

Current items include:

- Tailscale VPN-on-Demand testing;
- retire or archive the old Fusco backup after verifying Reese backups;
- improve power-cut DNS resilience for `grafana.reese`;
- continue operation archaeology and reconciliation where evidence becomes available.

If any of these grows into a sufficiently scoped project, it should receive an Operation name and be added to the Operation Archive properly.

Until then, they remain follow-up work.

This distinction exists to prevent:

> “We should probably check that sometime.”

from becoming an Active Operation with a start date nobody remembers.

## Future Work

Unapproved candidate work lives in:

- [Future Projects](/Future-Projects)

Current candidate names are:

- **Future Plex Migration**
- **Smarter Cupboard Environmental Control**
- **Local AI and Digital Butler Expansion**
- **Monitoring Coverage and Integration**

These names should match the Future Operations section of the Operation Archive exactly.

Nothing becomes approved merely because:

- spare hardware exists;
- a port is unused;
- the graph could theoretically contain another line;
- Root says “there is one other interesting possibility...”;
- Finch responds “go on.”

Historical evidence suggests the final condition should nevertheless be monitored carefully.

## Canon Status

Canon has been reconciled and now explicitly records the recurring identities and Estate lore used throughout The Library.

This includes:

- Finch — the MacBook Air and, operationally, Daniel when using it to interact with the homelab;
- Reese;
- Fusco;
- Bear;
- Carter;
- Shaw;
- Elias;
- Zoe;
- Root;
- Root Jr;
- HR;
- Old Blue;
- The Safe;
- The Annex;
- Reese Estate;
- Spinny McSpinnyface.

The Reese Estate living arrangements are also canonically recorded.

This was necessary because the server cabinet now has:

- an external guardian;
- a ground floor;
- a compute floor;
- a second-floor storage motor camp;
- a top floor;
- a rooftop resident.

At some point this stopped being a rack diagram and became property management.

## Critical Runbooks

The current critical runbooks include:

- [Plex](/Runbooks/Plex)
- [Arr Stack](/Runbooks/Arr-Stack)
- [Monitoring](/Runbooks/Monitoring)
- [Backups](/Runbooks/Backups)
- [Tailscale](/Runbooks/Tailscale)
- [WikiJS](/Runbooks/WikiJS)
- [Disaster Recovery](/Operations/Disaster-Recovery-Reese-Dies)

These pages should favour practical recovery information over storytelling.

The Committee is allowed jokes.

The person rebuilding Reese at 3am requires commands.

## Documentation Rules

- GitHub holds the published documentation.
- Wiki.js pulls from GitHub.
- Resolve factual conflicts using the established evidence hierarchy.
- Canon controls identity and established lore.
- The Operation Archive controls lifecycle state.
- Major operations should have a useful technical record.
- Committee dramatisation may accompany technical documentation where appropriate.
- Do not store credentials, tokens, passwords, private keys, or other secrets.
- Archive before deleting.
- Unknown details must remain explicitly unknown.
- Reconstruction must not manufacture evidence.
- Aliases must not inflate operation counts.
- Follow-up work must not silently become an Active Operation.
- An Arduino appearing during troubleshooting does not prove it participated in cable installation.
- Ports 8787 and 8788 are different numbers.

## Current Assessment

The Library is in a substantially healthier state than during the earlier integrity audit.

The core structure now has clear responsibilities:

> **Reality tells us what exists.**

> **Technical pages tell us how it works.**

> **The Operation Archive tells us what happened.**

> **Canon tells us who everybody is and, apparently, where they live.**

> **Future Projects tells Root which ideas have not yet been approved.**

Remaining work is primarily:

- historical reconstruction;
- occasional drift detection;
- keeping secondary indexes aligned;
- maintaining current runbooks;
- resisting the natural human tendency to document something three different ways.

The Library is now large enough to require documentation about the documentation.

This was inevitable.

---

## Committee Status Report

### The Library

> “My indexes currently agree with each other.”

### Finch

> “That shouldn't sound as impressive as it does.”

### Root

> “Progress is progress.”

### Old Blue

> “Back in my day we kept documentation in a text file called notes-final-v2-REAL.txt.”

### HR

> “That filename has been referred for investigation.”

### Bear

> *continues guarding the Estate and the electrons.*

**Overall Library Status: TICKETY BOO, SUBJECT TO THE USUAL GOBLINS.**