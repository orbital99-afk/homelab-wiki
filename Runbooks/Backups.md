---
title: Backups Runbook
description: Checks, failure handling, and restore safeguards for local snapshots and weekly off-site archives.
published: true
date: 2026-09-10T09:57:39.197Z
tags:
editor: markdown
dateCreated: 2026-07-15T00:00:00.000Z
---

# Backups Runbook

> **Warning:** If unsure, inspect before restarting. If still unsure, ask Root before committing crimes.

## Purpose

The backup process combines local snapshots with a selected weekly off-site archive; Daily HealthMonitor report zips rotate separately. See [Backups and Restore](/Infrastructure/Backups-and-Restore) for coverage and the dated verification record. On 10 September 2026, the off-site cron was confirmed as Sunday at 02:00 Pacific/Auckland. The historical operation records daily snapshots, but their current scheduler was not verified.

## Where It Lives

- Source host: Reese.
- Local snapshots: `/mnt/reese-backup/snapshots`; completed snapshots have a `SNAPSHOT_COMPLETE` marker.
- Off-site job: `/home/swankypants/backup.sh`; log: `/home/swankypants/backup.log`.
- Off-site source: selected live application, health, Library, systemd, and NUT paths, filtered by `/home/swankypants/reese-offsite-excludes.txt`. An existing completed snapshot is a prerequisite, not the archive source.
- Staging: `/mnt/reese-backup/offsite/reese-weekly-YYYY-MM-DD.tar.zst`.
- Remote destination: `onedrive:macmini-backup/offsite/` through rclone.
- Fusco may retain historical backup material that must not be deleted casually.

## Quick Health Check

```bash
df -h
systemctl status docker
```

Check local snapshot freshness and completion markers separately from the weekly archive and upload result. Review the most recent scheduled-job result and logs using the scheduler actually configured on Reese. A non-Sunday skip is not a new off-site backup. Retention currently reports excess archives without deleting them. Confirm the latest backup timestamp and inspect its contents. Verify that compose files, application configs, environment files, and required databases are represented without exposing secrets in notes or screenshots.

## Restart Procedure

Backups are jobs rather than a service to kick reflexively.

1. Read the failed job output and identify whether the source, network, authentication, capacity, or rclone operation failed.
2. Confirm `/opt/docker` is readable and OneDrive connectivity is available.
3. Check the configured schedule and command on Reese.
4. Before any rerun, inspect the script and its side effects. The inspected `backup.sh --dry-run` flag only populates an unused array; it does not prevent archive creation or upload. Do not use that flag as a safe preview. The Sunday guard also prevents a normal weekday invocation from uploading.
5. Confirm successful completion and inspect the resulting backup.

## Common Goblins

- **Permission Goblin:** The job cannot read Docker appdata or write temporary files.
- **Network or authentication failure:** OneDrive cannot be reached or the configured remote is no longer authorised.
- **Capacity issue:** Local staging or remote storage is full.
- **False success:** The job completes but excludes important files or contains no useful data.
- **Retention enthusiasm:** A cleanup rule removes the only known-good recovery point.

## Do Not Casually Delete

Never delete old backups merely because a newer backup exists. Archive or disable old Fusco/Synology backups first, prove Reese's replacement backup covers `/opt/docker` and key configs, and test a restore before final deletion. Do not alter rclone deletion or synchronisation behaviour without reviewing its consequences.

## Related Pages

- [Backups and Restore](/Infrastructure/Backups-and-Restore)
- [Disaster Recovery: Reese Dies](/Operations/Disaster-Recovery-Reese-Dies)
- [The Library Runbook](/Runbooks/WikiJS)
- [Saturday Maintenance Runbook](/Operations/Saturday-Maintenance-Runbook)
- [Known Goblins](/Case-files/Known-Goblins)
