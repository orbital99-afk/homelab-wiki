---
title: Operation Reception Desk
description: Document Caddy as the intended reverse proxy and front desk for friendly service-name requests reaching Reese.
published: true
date: 2026-09-02T10:42:01.477Z
tags: 
editor: markdown
dateCreated: 2026-07-16T10:58:07.008Z
---

# Operation Reception Desk

> **Status:** Completed — reception staffed; resilience work transferred to follow-on

> **Scope note:** This operation established the deployed local DNS and reverse-proxy layer. It does not claim public exposure or seamless Ethernet-to-Wi-Fi service failover.

## Objective

Give Reese a receptionist: friendly service names arrive at one front door, Caddy reads the hostname, and the visitor is sent to the correct application without presenting a socket coordinate at reception.

Practical objectives:

- resolve friendly names through AdGuard Home
- route them through Caddy
- conceal routine backend port numbers
- retain direct ports as an emergency side entrance
- validate the local LAN path
- keep the configuration backed up and recoverable

> “Finch should be able to ask for Grafana without shouting an extension number into the foyer.”

## Background

[Operation No More Colon Crimes](/Operations/Operation-no-more-colon-crimes) identified the usability problem. DNS could locate Reese, but Reese contained many offices and no receptionist. Elias / Tailscale could transport visitors to the property, but declined front-desk duties on contractual grounds.

The Committee therefore hired Caddy as receptionist, switchboard operator, hostname reader, and professionally unimpressed custodian of backend ports.

## Technical Architecture

```text
Local client
  → AdGuard Home DNS
  → Reese at 192.168.50.140
  → Caddy on ports 80/443
  → selected backend service
```

Responsibilities are deliberately separate:

- **AdGuard Home:** tells visitors where Reese is
- **Caddy:** decides which office receives the visitor
- **Docker / host networking:** carries the visitor down the corridor
- **Elias / Tailscale:** provides remote transport, not service-level reception

Caddy uses its internal certificate authority for HTTPS. The Caddy root certificate must be trusted on each client that expects warning-free HTTPS.

## Deployed Front Desk

The live Caddyfile validates successfully. Caddy runs in Docker with host networking, a read-only Caddyfile mount, persistent data/config volumes, and `restart: unless-stopped`.

AdGuard Home contains explicit enabled rewrites for the deployed `.reese` names. On 2 September 2026, the Committee tested all remaining local routes from a LAN client. Eighteen names resolved to `192.168.50.140` and returned valid application responses:

- `actual.reese`
- `home.reese`
- `grafana.reese`
- `uptime.reese`
- `library.reese`
- `seerr.reese`
- `sonarr.reese`
- `radarr.reese`
- `radarr4k.reese`
- `prowlarr.reese`
- `tautulli.reese`
- `prometheus.reese`
- `cadvisor.reese`
- `adguard.reese`
- `glances.reese`
- `netalertx.reese`
- `portainer.reese`
- `plane.reese`

HTTP redirects to HTTPS, Caddy reaches the intended backends, and direct backend access remains available for troubleshooting.

### The Former IPP Department

`ipp.reese` returned a 502 because Eaton IPP had been retired and nothing was listening at its former extension. The stale route and DNS rewrite were removed on 2 September 2026 after configuration backups and native validation.

> Reception regrets to announce that the Eaton IPP department no longer exists. Its forwarding address is “we stopped using it.”

## Validation Record

| Check | Result |
| --- | --- |
| Caddy deployed and running | Passed |
| Caddy configuration valid | Passed |
| AdGuard rewrites present | Passed |
| HTTP-to-HTTPS redirects | Passed |
| 18 current LAN routes reach applications | Passed |
| Obsolete IPP route removed | Passed |
| Timestamped configuration backups | Passed |
| Direct backend recovery access | Retained |
| Internal CA trusted on every client | Follow-on validation |
| Tailnet service-name path | Follow-on validation |
| Post-change reboot survival | Follow-on validation |
| Seamless Ethernet-to-Wi-Fi service failover | Not implemented; recovery access only |

## Ethernet Failure and the Emergency Side Entrance

Reese currently has:

- Ethernet at `192.168.50.140` with preferred route metric 100
- Wi-Fi at `192.168.50.36` with standby route metric 600
- Tailscale at `100.88.29.102`

If Ethernet fails, Reese should retain outbound connectivity through Wi-Fi and Tailscale should normally recover through that path. However, the `.reese` DNS records still point to the Ethernet service address. Wi-Fi therefore provides **recovery access**, not transparent LAN service failover.

This is intentionally a follow-on resilience problem. Reception is working; the building evacuation plan belongs to another committee, preferably one with fewer clipboards.

## Recovery and Bypass

If a friendly route fails:

1. Confirm the name resolves to Reese.
2. Check Caddy and the target service are running.
3. Validate the Caddyfile before any reload.
4. Review Caddy logs for backend connection errors.
5. Use the direct backend port temporarily if required.
6. Use Reese's Wi-Fi address or Tailscale address for recovery if Ethernet is unavailable.
7. Restore the timestamped Caddy or AdGuard backup if a configuration change caused the incident.

## Outcome

- Caddy is deployed as the front desk.
- AdGuard supplies the local service directory.
- Eighteen current friendly routes were validated on the LAN.
- Obsolete IPP paperwork was shredded, ceremonially but recoverably.
- Backend ports are now internal extensions rather than preferred navigation.
- Recovery access remains available through direct ports, Wi-Fi, and Tailscale.
- Certificate trust, tailnet testing, and reboot proof remain routine follow-on validation.
- Seamless network-interface failover was deliberately not smuggled into the project while the Committee was distracted.

## Mission Status

**COMPLETED — RECEPTION STAFFED AND ANSWERING CALLS**

> The receptionist is working. The emergency side entrance remains unlocked. Finch has been asked to stop laminating the old port list.

## Final Verdict

Caddy was found to be:

- validly configured
- appropriately backed up
- capable of reading hostnames
- able to route eighteen current services
- innocent of the retired IPP department's disappearance
- still not responsible for DNS, Wi-Fi physics, or Committee paperwork

The front desk is open. Finance confirms Caddy continues to receive no salary.
