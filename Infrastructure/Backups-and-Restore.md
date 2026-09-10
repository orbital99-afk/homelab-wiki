---
title: Backups and Restore
description: Current backup approach, retention safeguards, and restore principles for the homelab.
published: true
date: 2026-09-10T09:57:39.195Z
tags:
editor: markdown
dateCreated: 2026-07-15T00:00:00.000Z
---

# Backups and Restore

> **Warning:** Do not delete old backups just because a new backup exists. That is how horror movies start.

## Current Approach

Reese uses local snapshots and a separate weekly compressed off-site archive. The [completed backup redesign](/Operations/Operation-the-thirty-six-hour-goal) records daily local snapshots; their current scheduler was not verified in the 10 September 2026 read-only check.

That check confirmed the user cron runs `/home/swankypants/backup.sh` at **02:00 Sunday, Pacific/Auckland**. The script requires mounted backup storage and an existing snapshot with a `SNAPSHOT_COMPLETE` marker, then archives selected live paths: `/opt/docker`, the health and Library directories, `/etc/systemd/system`, and `/etc/nut`, subject to `/home/swankypants/reese-offsite-excludes.txt`. It does not archive the selected snapshot itself.

The archive is staged as `/mnt/reese-backup/offsite/reese-weekly-YYYY-MM-DD.tar.zst` and uploaded using `rclone copy` to `onedrive:macmini-backup/offsite/`. The 6 September 2026 log reports successful upload and completion at 02:07. This is log evidence, not an independent remote-content or restore verification.

Retention currently reports archives beyond the four-copy target without deleting them. Backup coverage and application consistency still require inspection and a restore test; the archive is deliberately filtered rather than a claim that all of `/opt/docker` is copied.

The Daily HealthMonitor report is zipped and rotated so recent reports remain available without collecting forever like digital newspapers in a hallway.

## Fusco and Historical Backups

Fusco previously held backup responsibilities. Any old Synology/Fusco backup may be retired only after confirming that Reese's local snapshots and selected off-site archive together preserve the application data and key configuration required to rebuild services. Review exclusions and prove recovery before retiring historical copies.

Never delete an old backup immediately. Archive or disable it first, allow the replacement process to complete several successful cycles, and perform a restore test before final removal.

## Restore Philosophy

- Backups are not real until restored.
- Configs matter more than vibes.
- Screenshots are not backups, but they are excellent breadcrumbs.
- Archive before deleting.
- Reese can be replaced; undocumented weirdness cannot.

## Restore Thinking

1. Identify the newest completed backup and inspect its contents.
2. Confirm compose files, environment files, databases, and application configs are present.
3. Restore into a staging location when possible rather than over the live copy.
4. Recreate Fusco mounts and verify paths before starting media services.
5. Start core infrastructure in dependency order, then validate each service.
6. Record the restore date, backup used, gaps found, and corrective work in The Library.

Credentials and secrets may require a separate protected recovery method. Document where they can be recovered without placing the secrets themselves in this export.
