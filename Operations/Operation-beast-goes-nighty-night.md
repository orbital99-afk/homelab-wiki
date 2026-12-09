---
title: Operation Beast Goes Nighty Night
description: How Beast learned to suspend when idle, wake for backups, and report for image duty when summoned from Finch.
published: true
date: 2026-12-09T08:42:00.000Z
tags:
editor: markdown
dateCreated: 2026-12-09T08:42:00.000Z
---

# Operation Beast Goes Nighty Night

> **Committee ruling:** A GPU workstation may sleep through the working day provided it completes its backups and answers when summoned. One cup of warm decaf silicon has been approved.

## Status

Completed 9 December 2026. Everyday idle suspend, scheduled backup from suspend, and manual wake for image generation all passed. The next full Sunday run is the routine follow-up with the new idle policy in place.

## Mission Brief

Beast is the Ubuntu GPU workstation. It needed to stay available for image generation and keep its backup schedule without having to stay awake all day. The operator should be able to wake it from Finch, use it, walk away, and trust it to find its own pillow.

Finch provides the **Wake Beast** app. Root Jr sends Wake-on-LAN and hosts the image API and Fleet Command. Beast runs SwarmUI, the Restic jobs, and the sleep policy. Reese keeps the minutes because somebody has to.

## Act I — The Sunday Dress Rehearsal

On 6 December, Beast entered deep suspend at 00:33 NZDT and resumed at 02:32 shortly before its scheduled Ubuntu backup. The Ubuntu and offline Windows jobs saved snapshots `bc45cbbe` and `6970f771`. The Google Drive offsite mirror finished at 05:55 with **3,148 matching files and zero differences**. A one-off post-backup check requested suspend, and Beast entered deep sleep three seconds after the mirror completed.

The three backup services run under blocking systemd sleep inhibitors while they work. Beast's backup timers have `WakeSystem=yes`. The pre-backup resume was consistent with a local timer wake, and the journal did not identify the trigger. Root Jr's magic packet belongs to the manual wake path.

Two persistent SSH tunnel definitions were still on Root Jr's disk, but neither was running when checked. Their earlier role in preventing sleep remained a lead. The successful suspend records established that Beast could sleep with those tunnels dormant.

## Act II — The Summoning and the Wrong Door

On 8 December, Beast suspended at 23:18 and resumed at 23:21 after Dan clicked **Wake Beast** on Finch. The app SSHs into Root Jr, whose `wake-beast` helper broadcasts a magic packet over the home LAN to Beast's USB Ethernet adapter and waits for its health port. The dedicated link and retired wake dongle are outside this path.

Beast was awake, yet the first image request returned HTTP 503. Root Jr's older Draw Things route was checking port `7859`, where nothing was listening. SwarmUI was answering on `7801`. The existing `/generate/swarm-noct` route produced a 1344 × 768 Krea Noct image on Beast in about 16 seconds. The Committee struck “Beast refuses to work after a nap” from the charge sheet.

For everyday use, click **Wake Beast**, wait for success, then submit the SwarmUI request. Image requests do not automatically wake Beast.

## Act III — The Bedtime Rules

The `beast-idle-sleep.timer` runs every two minutes. It requires at least an hour of desktop idle time and a clean readiness report before requesting suspend with systemd inhibitor checks enabled. Running and queued SwarmUI jobs, model loads, active remote sessions, backup activity, the backup protection window, and reported GPU activity can all defer sleep. If the endpoint or queue state is unavailable, Beast stays awake and tries again at the next check.

Simulated running, queued, unavailable, and drained states exercised the readiness logic. A live SwarmUI render raised the queue blocker and cleared it when the queue drained. Beast's health collector stays available after logout through user lingering.

Fleet Command reads the health endpoint over HTTP, so watching the countdown doesn't open an SSH session that becomes its own blocker. **Sleep allowed** means only the idle countdown remains, **Sleep ready** means the next check can request suspend, and **Blocked** gives the reason something else is keeping Beast awake.

## The Overnight Receipts

| 9 December, NZDT | Recorded outcome |
| --- | --- |
| 00:27:18 | The new idle policy put Beast into deep suspend. |
| 02:39:22 | Beast resumed just before the daily Ubuntu backup. |
| 02:39:57 | Restic completed successfully with snapshot `0798f7c9`. |
| 03:45:06 | The idle policy put Beast back into deep suspend. |
| 21:40:34 | Root Jr woke Beast on demand after 17 hours and 55 minutes asleep. |

The idle timer also logged a temporary health-endpoint failure and deferred sleep as designed. The next Sunday check covers the weekly Windows and offsite jobs under the new idle policy.

## Casualties and Lessons for Future Dan

- One obsolete image port was exposed as a very convincing impersonator of a sleeping workstation.
- A health port answering means Beast is reachable. A completed SwarmUI image confirms Beast is ready for image duty.
- Keep the sleep monitor outside the session it measures. Fleet Command can observe bedtime over HTTP while Beast's journal provides the evidence after resume.
- When investigating, compare `beast-idle-sleep.service`, the kernel suspend log, and the relevant backup service journal before reopening the case.

## Best Quote

> **Dan: Sleep ready · awaiting pillow.**

## Related Documentation

- [Operation Archive](/Operations/Operation-Archive)
- [Backups Runbook](/Runbooks/Backups)
