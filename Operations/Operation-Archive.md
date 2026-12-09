---
title: Operation Archive
description: Central register of documented, recovered, planned, and possibly fabricated homelab operations.
published: true
date: 2026-09-10T11:10:59.899Z
tags:
editor: markdown
dateCreated: 2026-07-15T00:00:00.000Z
---

# Operation Archive

## The Official Register Of Things That Somehow Became Operations

The Operation Archive is the central lifecycle register for missions undertaken, proposed, remembered, reconstructed, or confidently mentioned by somebody who then failed to write the page.

It exists because:

> “Didn't we do something about that?”

is not a reliable archival strategy.

Conflicts are reconciled using:

> **reality/current evidence > canonical technical operation page > Operation Archive > secondary indexes**

If stronger evidence establishes a different status, update this register.

An old Archive entry must never be allowed to overrule physical reality merely because it was written first and sounds confident.

> **Archive note:** Some entries were recovered from memory, old chats, Ancient Texts, and fragments discovered during Library archaeology. Treat recovered material as evidence leads until properly filed and validated.

> **Technical record note:** The technical record is authoritative. Committee dialogue is also authoritative, but for entirely different reasons.

Newly recovered fragments belong in the [Recovered Operations Inbox](/Operations/Recovered-Operations-Inbox).

When enough evidence exists to create a dedicated record, begin with the [Operation Template](/Operations/Templates/Operation-Template).

Statuses describe the evidence currently held by The Library.

They do **not** necessarily describe the current state of every underlying service.

Where the Archive knows only a name, it says so.

Root has specifically been asked not to improvise the missing incident report merely because the title sounds interesting.

A reconstruction that only repeats an Archive entry is not independent confirmation.

The Library requires evidence, not vibes.

Mostly.

## Lifecycle Rules

Operations belong in one of the following broad states:

- **Documented Operations** — dedicated page or case file exists with useful evidence.
- **Recovered From Memory** — a real operation appears to have existed, but historical evidence remains incomplete.
- **Referenced But Not Yet Filed** — enough context exists to know the work was discussed or performed, but the dedicated record is still missing.
- **Future Operations** — candidates only; not approved simply because somebody became enthusiastic.
- **Possible Committee Fabrications** — names exist, but evidence of a formally opened Operation does not.

When an operation changes state, move it.

Do not leave copies of it scattered across several sections like a lifecycle-themed shell game.

## Documented Operations

These operations have a dedicated page or case file containing useful evidence.

They are the respectable citizens of the Archive.

Some of them are respectable only in the technical sense.

| Operation | Status | System / Area | Summary | Needs Page? |
|---|---|---|---|---|
| [Operation Beast Goes Nighty Night](/Operations/Operation-beast-goes-nighty-night) | Completed | Beast idle sleep and backups | Verified automatic suspend, backup wake and return to sleep, and manual Wake-on-LAN from Finch followed by SwarmUI generation. Full Sunday run under the new idle policy is routine follow-up. | No |
| [Operation Ethernet Everywhere All at Gigabit](/Operations/Operation-ethernet-everywhere-all-at-gigabit) | Completed | Physical network and house cabling | Repurposed retired telephone Cat5, moved the main router to the garage, delivered dedicated gigabit feeds, and later documented a separate Wi-Fi-to-wired mDNS investigation involving IGMP Snooping. The Arduino has been formally acquitted of cable-pulling charges. | No |
| [Operation Cupboard Wind Tunnel](/Operations/Operation-cupboard-wind-tunnel) | Completed | Cupboard cooling and environmental control | Built and installed proportional, failsafe cupboard cooling around an Arduino UNO R4 WiFi fan controller, with temperature telemetry and later Wi-Fi reliability follow-up. | No |
| [Operation Bring Root Inside The Machine](/Operations/Operation-bring-root-inside-the-machine) | Completed | Root Jr commissioning and deployment | Commissioned Root Jr, a Mac mini M4 Pro with 48 GB unified memory, as a local AI system and additional homelab compute platform with Tailscale integration, health tooling, UPS monitoring, and the apparently critical distinction that health lives on port 8787 while the Library lives on 8788. | No |
| [Operation Copycat Deluge](/Seedbox/Operation-Copycat-Deluge) | Completed | Seedbox and media acquisition | Evaluated Deluge alongside the existing rTorrent workflow and completed category-aware export automation testing. | No |
| [Operation Is Reese Being Slowly Baked?](/Operations/Operation-is-Reese-being-slowly-baked) | Completed | Reese and cupboard environment | Investigated Reese's thermal conditions and established ongoing environmental monitoring. Monitoring continues because computers remain stubbornly committed to producing heat. | No |
| [Operation The Fan Was Fine, Ubuntu Was Just Vibes](/Operations/Operation-the-fan-was-fine-ubuntu-was-just-vibes) | Completed | Reese thermal management | Reopened the thermal investigation after CPU temperatures exceeded 100°C, identified the missing Apple-specific fan-control layer under Ubuntu, and restored stable temperatures with macfanctld. The fan was innocent. Ubuntu had simply chosen interpretive cooling. | No |
| [Operation The Router Has Decided Who Deserves Bandwidth](/Operations/Operation-the-router-has-decided-who-deserves-bandwidth) | Completed | Router QoS and network performance | Documented the QoS incident where enabling the feature reduced throughput and disabling it restored performance, with the router briefly promoting itself to Chief Packet Bureaucrat. | No |
| [Operation Spinny Rust Prison Break](/Operations/Operation-spinny-rust-prison-break) | Completed | Reese storage and migration | Retired Reese's old spinning disk and enabled the SSD-era migration work that followed. | No |
| [Operation Build The Library](/Operations/Build-the-library) | Completed | The Library | Established Wiki.js and PostgreSQL on Reese as the homelab documentation system, thereby ensuring future archaeology would at least have filing cabinets. | No |
| [Operation Electrons Are A Privilege, Not A Right](/Operations/Operation-electrons-are-a-privilege-not-a-right) | Completed | Bear and power monitoring | Connected Bear to Reese through NUT and integrated UPS health with Prometheus, Grafana, HealthMonitor, and ntfy. Bear was formally appointed Guardian of the Electrons. | No |
| [Operation Morning Existential Crisis Report](/Operations/Operation-morning-existential-crisis-report) | Completed | HealthMonitor and daily reporting | Created the automated daily homelab health report, corrected its cron path, and added ZIP retention, email, and ntfy delivery. The machines may now schedule their existential crises. | No |
| [Operation Creepy Van Network](/Operations/Operation-creepy-van-network) | Completed | Tailscale and remote access | Established secure tailnet access and MagicDNS without public exposure; VPN-on-Demand testing and broader friendly-name integration remain planned as follow-up. | No |
| [Operation No More Colon Crimes](/Operations/Operation-no-more-colon-crimes) | Completed | Friendly service naming | Local naming rollout completed; recovered 2 September 2026 Reception Desk evidence records eighteen validated names. Resilience follow-up remains separate. The colon's reign of terror was significantly reduced. | No |
| [Operation Reception Desk](/Operations/Operation-reception-desk) | Completed | Caddy and service routing | AdGuard and Caddy deployed; recovered 2 September 2026 technical record documents eighteen validated LAN routes. Resilience and remote-client follow-up remain separate. Zoe approves of the presentation. | No |
| [Operation Fusco, Open The Damn Door](/Operations/Operation-fusco-open-the-damn-door) | Completed | Fusco storage and SMB mounts | Configured reliable CIFS mounts on Reese so Plex, the Arr stack, backups, and other services could use consistent storage paths instead of standing outside Fusco rattling the handle. | No |
| [Operation Preventative Existential Crisis](/Operations/Operation-preventative-existential-crisis) | Completed | Weekly homelab maintenance | Established the recurring review of updates, containers, storage, Bear, backups, notifications, and core service health. The operation is recurring because entropy refuses to unsubscribe. | No |
| [Operation Why Is My 1080p Radarr Hoarding 4K Movies](/Operations/Operation-why-is-my-1080p-radarr-hoarding-4k-movies) | Completed | Media request routing and Radarr quality profiles | Documented the Seerr request override that routed a movie into Radarr1080 with an Ultra-HD profile and required reassignment to Radarr4K. | No |
| [Operation One Does Not Simply Migrate Plex](/Operations/Operation-one-does-not-simply-migrate-plex) | Completed | Plex migration from Fusco to Reese | Documented the migration of Plex to Reese, including preparation, backups, path and mount checks, validation, and the unexpectedly easy handover, which remains suspicious. | No |
| [Operation I Swear We Automated This](/Operations/Operation-i-swear-we-automated-this) | Completed | Monitoring stack persistence and automation | Documented the move from manually started monitoring components to persistent systemd-managed services, with reboot validation and recurring automation lessons. | No |
| [Operation: The Thirty-Six-Hour Goal That Was Scored, Rescinded, Scored Again, and Eventually Entered Library Folklore](/Operations/Operation-the-thirty-six-hour-goal) | Completed | Backups and HealthMonitor | Replaced a roughly 36,000-file, 19GB off-site sync with one approximately 1.2GB weekly archive, added truthful HealthMonitor reporting, and survived a thirty-six-hour goal review. After extensive VAR consultation, the goal stands. | No |
| [Operation Copycat: The Whitespace Assassin & The Rain Dance Tunnel](/Case-files/Whitespace) | Completed | Seedbox automation | Resolved the case-file investigation into whitespace and script behaviour encountered during Operation Copycat Deluge. Whitespace was eventually apprehended. | No |

## Recovered From Memory

These names survive in overview pages, Ancient Texts, operation references, or the collective memory of people who were apparently too busy doing the work to document the work.

The linked stubs preserve historically recorded completion.

They do **not** prove that reconstruction is finished.

Original dates, procedures, scope, and independent validation may remain unrecovered.

A stub existing is not the same thing as history being complete.

| Operation | Status | System / Area | Summary | Needs Page? |
|---|---|---|---|---|
| [Operation SSD Rebirth](/Operations/Operation-ssd-rebirth) | Completed | Reese storage | Reconstructed evidence stub for follow-on work enabled by Spinny Rust Prison Break; exact dates and procedure remain unrecovered. | No |
| [Operation Get In Loser, We're Migrating](/Operations/Operation-get-in-loser-were-migrating) | Completed | Reese migration | Reconstructed evidence stub for the historical Reese migration; exact scope, dates, and procedure remain unrecovered. | No |
| Operation DNS Shenanigans | Referenced | DNS and network | Recovered operation name; no reliable incident details are established. The name alone is unfortunately entirely believable. | Yes |

## Historical Aliases

Sometimes the same Operation acquired more than one title because apparently naming things is itself an iterative engineering process.

- **Operation One Does Not Simply Move Plex** is an alias of [Operation One Does Not Simply Migrate Plex](/Operations/Operation-one-does-not-simply-migrate-plex).

Count the canonical operation once.

Do not inflate the completed-operation total by counting aliases unless the Committee is attempting to improve quarterly figures.

## Referenced But Not Yet Filed

These operations have useful context elsewhere in The Library but still deserve their own dedicated page.

This section is essentially the Archive saying:

> “We know something happened. Somebody please write it down properly.”

| Operation | Status | System / Area | Summary | Needs Page? |
|---|---|---|---|---|
| Operation Environmental Reconnaissance | Referenced | Reese and cupboard environment | Named as a follow-on to the completed baking investigation for long-term monitoring, seasonal analysis, trends, alerting, and possible automated cooling. A later thermal record says the dedicated page is pending, but no independent record establishes current activity or a completed outcome; reconstruction remains required. | Yes |

## Future Operations

These are candidates from the [Future Projects](/Future-Projects) desk.

They are **not active Operations**.

Finch has not necessarily signed the paperwork.

Root saying:

> “There is one other interesting possibility...”

does not constitute approval.

Neither does Finch replying:

> “Go on.”

Although historically this should be treated as a warning condition.

The names below should match `Future-Projects.md` exactly.

| Operation | Status | System / Area | Summary | Needs Page? |
|---|---|---|---|---|
| Future Plex Migration | Planned | Plex and media services | Proposed plan for the next Plex migration before any service or path is moved. The target remains undefined, which is considered a useful prerequisite to not migrating anything yet. | Yes, when approved |
| Smarter Cupboard Environmental Control | Planned | Reese and cupboard environment | Proposed expansion of the proportional, failsafe cooling and telemetry already installed by Operation Cupboard Wind Tunnel; define additional control, coverage, seasonal analysis, or another specific outcome before approval. More sensors are not automatically a project. | Yes, when approved |
| Local AI and Digital Butler Expansion | Planned | Local compute and assistance | Proposed expansion of Root Jr and Digital Butler capability through additional models, tooling, integrations, telemetry, storage, networking, or other clearly scoped work. The phrase “we'll just run a small local model” is not accepted as a scope boundary. | Yes, when approved |
| Monitoring Coverage and Integration | Planned | Monitoring | Proposed extension of useful monitoring where a clear signal, response, and owner exist. More graphs alone do not constitute preparedness, regardless of how satisfying Grafana looks in dark mode. | Yes, when approved |

### Future Operation Approval Rule

A future candidate becomes a real Operation only when there is enough information to define:

1. the problem;
2. the objective;
3. the affected systems;
4. the intended outcome;
5. validation;
6. rollback or recovery where appropriate.

At that point:

- assign the Operation a proper name;
- create its page;
- move it into the correct Archive section;
- update `Future-Projects.md`;
- remove or retire the old candidate entry;
- try very hard not to accidentally create three versions of the same project again.

## Possible Committee Fabrications

These names currently exist as title cards inside practical runbooks.

They are valid canon-adjacent labels.

There is no evidence that Finch formally opened an Operation under those names.

This does not make them false.

It merely means the Committee was enjoying itself without completing the paperwork.

| Operation | Status | System / Area | Summary | Needs Page? |
|---|---|---|---|---|
| [Operation Aluminium Crab Down](/Operations/Disaster-Recovery-Reese-Dies) | Referenced | Reese disaster recovery | Emergency runbook title for a recovery plan to rebuild Reese from backup on replacement hardware. | No; use the runbook |

## Archive Maintenance Rules

When maintaining this page:

- do not infer completion merely because a system currently works;
- do not infer activity merely because a future page mentions an idea;
- do not let stale secondary indexes overrule stronger evidence;
- do not backfill historical details unless evidence supports them;
- do not treat aliases as separate Operations;
- do not classify recurring monitoring as an active construction project merely because it continues running;
- do not let reconstructed pages manufacture evidence for themselves;
- do not accuse Arduino boards of infrastructure work they did not perform.

When stronger evidence appears, update the Archive.

The Archive is a register.

It is not a shrine.

It is allowed to become more accurate.

## Relationship To Canon

The Archive controls **operation lifecycle state**.

[Canon](/Canon) controls **identity and established lore**.

Technical pages control **implementation reality**.

In practical terms:

> **Canon:** Who is Bear?

> **Technical documentation:** What is Bear reporting right now?

> **Operation Archive:** What did we do to Bear, when did we do it, and why did it receive an Operation name?

This division should prevent Future Daniel from having to reconcile infrastructure state, character lore, and operation history using interpretive archaeology.

## Final Archive Rule

If an operation gains:

- real work;
- evidence;
- consequences;
- an actual outcome;

give it a page and move it to the correct section.

If it gains only a better joke:

the Committee will hear the proposal after lunch.

If it gains a hardware purchase:

Root formally requests legal representation.

---

## Committee Closing Statement

### Root

> “The Archive is now orderly.”

### Finch

> “You added a section called Possible Committee Fabrications.”

### Root

> “Orderly does not mean boring.”

### Bear

> *guards the Estate while monitoring the electrons.*

### Old Blue

> “Back in my day, an archive was a folder.”

### HR

> “There are no indentation offences currently before the department.”

### The Library

> “I have receipts.”

Motion carried.

**The Operation Archive remains the official lifecycle register.**