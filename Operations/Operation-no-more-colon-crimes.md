---
title: Operation No More Colon Crimes
description: Replace raw host-and-port service addresses with memorable local names through distinct DNS and reverse-proxy layers.
published: true
date: 2026-07-16T00:00:00.000Z
tags:
editor: markdown
dateCreated: 2026-07-16T00:00:00.000Z
---

# Operation No More Colon Crimes

> **Status:** Completed — local service naming deployed; resilience and remote-client follow-up remain separate.

## Completion Evidence

The recovered 2 September 2026 [Operation Reception Desk](/Operations/Operation-reception-desk) record documents eighteen local service names resolving through AdGuard Home to Reese and reaching their applications through Caddy. The same dated Mission Control snapshot records Friendly Service Naming as complete. The earlier architecture-only status is superseded by this deployment evidence.

The Wiki-only edit of this page contained just a login URL. This completion summary was reconstructed on 10 September from the intact Reception Desk technical record; it is not a recovered copy of the missing original prose. Git history preserves the earlier design record.

## Outcome

- Eighteen local friendly names were documented as validated on 2 September.
- AdGuard Home provides DNS resolution; Caddy provides hostname-based routing.
- HTTP redirects to HTTPS; clients require trust in the Caddy internal certificate authority for warning-free HTTPS.
- Direct backend ports remain available for troubleshooting.
- The obsolete IPP name and route were removed.

See the canonical [Reception Desk validation record](/Operations/Operation-reception-desk) for the route inventory and scope. This records historical LAN validation, not a fresh test of all eighteen routes or all tailnet clients.

## Follow-up

Power-cut resilience, Ethernet-to-Wi-Fi failover, and remote-client validation remain separate follow-up work. They do not reopen the completed local naming rollout.

> The ports may remain. The colons will no longer govern us.

## Related Documentation

- [Operation Archive](/Operations/Operation-Archive)
- [Operation Reception Desk](/Operations/Operation-reception-desk)
- [Recovered Operations Inbox](/Operations/Recovered-Operations-Inbox)
