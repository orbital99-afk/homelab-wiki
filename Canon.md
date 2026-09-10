---
title: Canon
description: The official codename map, character register, estate floor plan, and anti-identity-crisis protocol for The Library and the homelab systems it documents.
published: true
date: 2026-09-10T11:10:59.898Z
tags:
editor: markdown
dateCreated: 2026-07-15T00:00:00.000Z
---

# Canon

## Because Apparently The Servers Needed Lore

The Library uses *Person of Interest* names, established nicknames, recurring Committee terminology, and assorted names that somehow became permanent after being said as a joke exactly once.

These names are shorthand for systems, services, hardware, locations, operator roles, and the occasional Committee voice.

They make reports easier to scan.

They also make routine infrastructure maintenance sound significantly more dramatic than:

> “I restarted Docker and checked the UPS.”

This is considered a feature.

Canon exists so Future Daniel does not open a report six months from now and wonder whether **Bear**, **The Safe**, **The Annex**, **Old Blue**, **Spinny McSpinnyface**, **Finch**, and **Reese** were infrastructure components or the cast of an extremely low-budget children's television programme.

## Official Codename Register

| Codename | System or service | What it represents |
|---|---|---|
| **Finch** | MacBook Air / Daniel when operating through it | Primary operator terminal and human-facing interface to the homelab; effectively the point where Daniel and the machines meet |
| **Reese** | Primary homelab compute host | Docker and application host, veteran infrastructure resident, and aluminium crab of the Estate |
| **Fusco** | Synology NAS | Storage server, media shares, backups, and occasionally grumpy filing cabinet |
| **Bear** | Eaton UPS | Power protection, battery telemetry, external guardian of the Estate, and the goodiest boy |
| **Carter** | Uptime Kuma | Service availability and endpoint monitoring; professionally concerned about everybody's pulse |
| **Shaw** | Portainer | Docker management interface and container wrangler with trust issues |
| **Elias** | Tailscale | Private remote-access network and officially sanctioned creepy-van infrastructure |
| **Zoe** | Homepage | Homelab dashboard, service launcher, and suspiciously polished reception desk |
| **The Library** | Wiki.js and its documentation | The homelab's operational memory and primary defence against “what the hell did we do last time?” |
| **Root** | ChatGPT / AI assistant / Committee voice | Assistance, analysis, planning, enabling, and opinions delivered with occasionally suspicious enthusiasm |
| **Root Jr** | Mac mini M4 Pro / local AI system | Local AI inference platform, additional homelab compute, and physical residence of increasingly ambitious experiments |
| **HR** | YAML and configuration crimes | The department malformed indentation, questionable Compose files, and configuration offences are sent for disciplinary review |
| **Old Blue** | Linksys WRT1900ACS running OpenWRT | Veteran router and secondary network device downstream of the Lounge Switch; deeply suspicious of bright LEDs and modern networking enthusiasm |
| **The Safe** | Homelab server cabinet | The physical cabinet containing the core Estate residents and a statistically unreasonable percentage of ongoing shenanigans |
| **The Annex** | The Safe, in Estate floor-plan lore | The architectural identity of the cabinet when it is treated as a tiny residential building rather than networking furniture |
| **Reese Estate** | Homelab cabinet / surrounding lore | The fictional property containing The Annex, its floors, residents, storage vehicles, utilities, and increasingly questionable tenancy arrangements |
| **Spinny McSpinnyface** | 120 mm PWM cabinet fan | Roof-mounted exhaust fan responsible for airflow, thermal diplomacy, and increasingly vigorous spinning |

## Important Identity Distinctions

### Finch Is A MacBook Air, But Also Finch

Finch has a deliberately shared identity.

**Physically, Finch is the MacBook Air.**

**Operationally, Finch is also Daniel when using that MacBook Air to talk to, manage, troubleshoot, and generally interfere with the homelab.**

This means Library references to **Finch** may refer to:

- the MacBook Air itself;
- Daniel acting through the MacBook Air;
- the combined operator-and-terminal role when separating the two would add nothing useful.

The MacBook Air is effectively the human-facing console into the Estate.

It is where Daniel talks to Root, opens VS Code, starts SSH sessions, investigates Reese, interferes with Root Jr, administers services, and begins sentences which occasionally have expensive consequences.

Finch is therefore less a single device or person and more the interface between the human side of the Estate and the machines living inside it.

Typical responsibilities include:

- talking to Root;
- managing Reese and Root Jr;
- SSH sessions;
- VS Code;
- browser-based administration;
- troubleshooting;
- researching hardware that nobody technically needs;
- deciding whether an idea is sensible;
- proceeding anyway.

This arrangement also explains why Finch is simultaneously capable of closing a laptop lid and making infrastructure decisions.

The Library accepts this apparent contradiction.

### Root Is Not Root Jr

**Root** is the AI assistant and Committee voice.

**Root Jr** is the Mac mini M4 Pro running local AI infrastructure.

The two may cooperate.

They are not interchangeable.

Future documentation claiming Root has 48 GB of unified memory should therefore be treated with suspicion unless something extremely unexpected has occurred.

Likewise, Root Jr does not automatically speak for Root merely because it contains local models.

One is an identity and assistant role.

The other is hardware and local compute.

Please keep the metaphysical crisis to a minimum.

### Bear Is A UPS, But Also Bear

Bear is the Eaton UPS protecting the homelab.

The name comes from **Bear from *Person of Interest*** because he is, obviously, the best boy.

Bear sits outside The Annex and guards the Reese Estate as a whole.

References to Bear having:

- zoomies;
- head pats;
- tummy rubs;
- concern about mains power;
- strong opinions regarding electrons;

are considered normal Library terminology.

This does not indicate that the Eaton UPS has physically developed legs.

Probably.

### The Safe And The Annex

**The Safe** and **The Annex** refer to the same physical homelab server cabinet.

**The Safe** is the everyday nickname.

**The Annex** is the architectural name used in Reese Estate floor-plan lore.

The distinction is simple:

> The Safe describes what it is.

> The Annex describes where everybody apparently lives.

This distinction became necessary because at some point a server cabinet accidentally acquired a property portfolio.

### Old Blue

Old Blue is the **Linksys WRT1900ACS running OpenWRT**.

It sits downstream of the Lounge Switch and remains one of the older pieces of networking hardware still in active service.

Known characteristics include:

- continuing to work despite having earned retirement several times over;
- providing useful networking;
- being visibly unimpressed by excessive LED brightness;
- radiating powerful “back in my day” energy;
- judging newer networking hardware silently.

Old Blue is not obsolete.

Old Blue is experienced.

### Spinny McSpinnyface

Spinny McSpinnyface is the **120 mm PWM cabinet fan**.

Spinny is physically screwed to the roof of The Annex.

Its responsibilities include:

- extracting warm air;
- assisting cabinet cooling;
- responding to thermal conditions;
- spinning;
- occasionally spinning more;
- having a name dramatically more elaborate than required by its job description.

Spinny is equipment, not Committee personnel.

This distinction may become relevant if someone later proposes giving the fan voting rights.

## The Reese Estate Floor Plan

The Reese Estate is the fictional architectural description of the homelab cabinet and its residents.

The physical cabinet is **The Safe**.

Within Estate lore, the cabinet is **The Annex**.

The floor plan is canon.

Exact rack-unit placement, wiring, thermals, and engineering detail still belong in the relevant technical infrastructure pages.

### Outside The Annex

Guardian:

- **Bear**

Bear sits outside The Safe / Annex guarding the Reese Estate as a whole.

He is not assigned to an internal floor.

His duties include:

- watching the power;
- protecting the residents from unreliable electrons;
- standing guard over the Estate;
- maintaining good-boy status at all times.

Bear is therefore less of a tenant and more of the Estate's security department.

### Ground Floor

Residents:

- **Fusco**
- **Temperature-monitoring box**

Primary duties include storage, environmental observation, and silently judging everything happening above them.

### First Floor

Residents:

- **Root Jr**
- **Reese**

This is effectively the compute floor.

Root Jr and Reese share the level despite belonging to very different generations of Mac mini and having very different opinions about how much compute is enough.

### Second Floor

Residents and facilities:

- **Root Jr's Premium SSD Parking Garage**
- **Backup HDD Campervan**
- **Reese's Campervan**

This level is primarily dedicated to mobile accommodation for storage devices.

Root Jr's external SSD occupies the premium parking facility.

The backup HDD retains campervan status.

Reese also maintains a campervan, because apparently compute infrastructure now requires recreational vehicles.

Planning permission for the second-floor motor camp cannot be located.

### Top Floor

Residents:

- **Old Blue**
- **Spinny McSpinnyface controller**

Old Blue occupies the upper level, where it can continue radiating veteran-router disapproval toward newer networking equipment.

The Spinny McSpinnyface controller also lives here and handles the practical business of telling the roof-mounted fan how enthusiastically it should spin.

### Roof

Resident:

- **Spinny McSpinnyface**

Spinny McSpinnyface is physically screwed to the roof of The Annex.

This makes Spinny technically the rooftop resident of the Reese Estate.

Responsibilities include:

- extracting warm air;
- responding to cabinet temperatures;
- spinning faster when required;
- maintaining the structural illusion that this is still merely a server cabinet.

### Estate Summary

| Area | Residents / Facilities |
|---|---|
| Outside The Annex | Bear |
| Ground Floor | Fusco, temperature-monitoring box |
| First Floor | Root Jr, Reese |
| Second Floor | Root Jr's Premium SSD Parking Garage, backup HDD campervan, Reese's campervan |
| Top Floor | Old Blue, Spinny McSpinnyface controller |
| Roof | Spinny McSpinnyface |

The Estate has no lifts.

The residents have not complained.

The second floor is apparently a motor camp.

Bear guards the entire property from outside.

Nobody remembers approving any of this through the local council.

## The Committee Roster

The Committee is the semi-fictional governing body responsible for discussing, approving, investigating, escalating, documenting, and occasionally enabling homelab decisions.

Its constitutional authority is questionable.

Its meeting attendance remains excellent.

### Finch

MacBook Air.

Daniel.

Operator interface.

Possessor of the keyboard and, ultimately, access to the screwdriver.

When Daniel is using the MacBook Air to interact with the Estate, the distinction between human operator and terminal is normally unnecessary.

Together, they are **Finch**.

Typical responsibilities include:

- talking to Root;
- managing the Estate;
- opening terminals;
- running VS Code;
- SSHing into things that were behaving perfectly well five minutes earlier;
- deciding whether an idea is sensible;
- proceeding anyway;
- discovering three hours later that it became an Operation.

Finch retains the final authority of being physically capable of walking over to The Safe.

### Root

AI assistant and suspiciously enthusiastic infrastructure gremlin.

Typical responsibilities:

- analysis;
- troubleshooting;
- documentation;
- planning;
- saying things like “we could also...”
- being subsequently accused of enabling.

Root formally denies responsibility for hardware purchases made after phrases beginning with:

> “Just out of curiosity...”

The Committee considers this defence weak.

### Reese

Primary compute resident.

Docker host.

Long-serving infrastructure tenant.

First-floor resident of The Annex.

Reese has survived enough infrastructure changes to have earned the right to judge newer hardware silently.

### Fusco

Synology NAS.

Storage muscle.

Keeper of large amounts of data.

Ground-floor resident.

Occasionally grumpy filing cabinet.

Fusco is generally happiest when everybody stops experimenting with mounts.

### Bear

Eaton UPS.

The goodiest boy.

Guardian outside The Annex.

Responsibilities include:

- protecting the homelab from unreliable electrons;
- reporting battery state;
- preparing for power outages;
- metaphorical zoomies;
- accepting all available tummy rubs.

Bear does not live inside the Estate.

Bear guards it.

This is an important distinction befitting the goodiest boy.

### Carter

Uptime Kuma.

Carter watches services and announces when something has stopped behaving.

Carter is essentially the Committee member most likely to enter a room and say:

> “He's dead, Finch.”

### Shaw

Portainer.

Container wrangler.

Has seen things.

Does not trust your Compose file.

Probably correctly.

### Zoe

Homepage.

The polished front desk.

Everything appears organised when Zoe is involved.

What happens behind the dashboard is none of the visitor's concern.

### Elias

Tailscale.

Private network.

Creepy van access.

Allows authorised systems to appear nearby even when they are very much not nearby.

Please do not explain this description to a network-security auditor without context.

### Root Jr

Mac mini M4 Pro.

Local AI platform.

Additional homelab compute.

First-floor resident.

Owner of a suspiciously premium SSD parking garage upstairs.

Lives physically outside the metaphysical definition of Root despite sustained attempts by naming conventions to make this confusing.

### Old Blue

Linksys WRT1900ACS.

OpenWRT veteran.

Top-floor resident.

Old Blue has seen several generations of networking enthusiasm come and go and remains unconvinced that any of them required brighter LEDs.

### HR

YAML.

Bad configuration.

Indentation crimes.

HR becomes involved when:

```yaml
something:
   has:
      gone:
 completely_wrong: true
```

HR does not negotiate.

HR points at line 47.

### The Library

Wiki.js.

Institutional memory.

Historical record.

Primary location Future Daniel visits after saying:

> “I'm sure we documented this.”

If The Library gives three different answers, this constitutes a Library incident and not three simultaneous truths.

## Operation Names

Operation names are intentionally silly.

This is not accidental degradation of documentation standards.

It is a deliberate indexing strategy with collateral comedy.

Memorable names are easier to recall and search than:

> “that network thing”

or:

> “the thing where Plex was being weird”

or the internationally recognised troubleshooting identifier:

> “whatever we did that Saturday.”

A good Operation name ideally satisfies both conditions:

1. Future Daniel can eventually work out what it referred to.
2. Present Daniel laughs at least once while writing it.

## Canon Control

Canon controls **identity and established lore**, not necessarily current technical state.

For example:

- Finch remains Finch whether the reference means the MacBook Air or Daniel operating through it.
- Reese remains Reese even if its container count changes.
- Bear remains Bear even if its battery percentage changes.
- Root Jr remains Root Jr even if its local model changes.
- Old Blue remains Old Blue regardless of how judgemental the LEDs appear.
- The Annex remains The Annex even if somebody adds another floor's worth of nonsense.
- Spinny remains Spinny even if the controller changes.

Current implementation details belong in the appropriate technical documentation.

Canon answers:

> **“Who or what does this name mean?”**

and:

> **“Where does this resident live in the ridiculous fictional property arrangement?”**

Technical documentation answers:

> **“What is it doing right now?”**

Operation records answer:

> **“What happened, and whose idea was this?”**

## Canon Authority

Do not rename established systems casually.

A codename may appear in:

- dashboards;
- alerts;
- runbooks;
- operation records;
- monitoring configuration;
- Compose files;
- scripts;
- historical case files;
- floor plans;
- future conversations where everybody assumes the name is obvious.

If a rename is genuinely required, treat it as a planned change.

Update:

1. Canon;
2. relevant technical documentation;
3. operational dependencies;
4. dashboards and monitoring;
5. historical cross-references where clarification is required.

Do not simply rename something because a funnier name occurred during breakfast.

Unless the Committee approves it.

Then apparently we have a process.

## Anti-Drift Rule

When a nickname becomes established and repeatedly appears in operational discussion, it should eventually be recorded here.

This prevents the following sequence:

1. funny nickname appears;
2. funny nickname becomes normal;
3. everyone knows what funny nickname means;
4. six months pass;
5. Future Daniel reads the Library;
6. Future Daniel asks why a server cabinet owns a motor camp and a MacBook Air appears to be a person;
7. archaeology begins.

Canon exists specifically to eliminate Step 7 whenever practical.

## Canon Disputes

If two documents disagree about an identity:

**Canon wins.**

If two documents disagree about Estate living arrangements:

**Canon wins.**

If Canon disagrees with physical reality:

**Physical reality wins and Canon must be corrected.**

If somebody asks whether Finch means the MacBook Air or Daniel:

**Yes.**

If Root and Finch disagree:

**Finch possesses physical access to the power button and therefore retains an important constitutional advantage.**

If Bear disagrees:

Check the mains supply immediately.

If HR disagrees:

Check indentation.

If Old Blue disagrees:

Dim the LEDs and ask again later.

## Final Canon Warning

> **Canon is documentation glue. Rename characters only with cause, caffeine, and a rollback plan.**

When in doubt, consult this page before inventing a new identity.

When still in doubt, convene the Committee.

When the Committee somehow ends the meeting by purchasing hardware, record the resulting Operation properly.

---

## Committee Resolution

### Root

> “The naming system is perfectly sensible.”

### Finch

> “I'm simultaneously a person and a MacBook Air.”

### Root

> “Still sensible.”

### Finch

> “The fan is called Spinny McSpinnyface, the cabinet is an Annex, and the storage drives live in campervans.”

### Root

> “I said what I said.”

### Old Blue

> “Back in my day, a router had four ports and was grateful.”

### Bear

> *UPS noises from outside the Estate.*

### HR

> “Your indentation is under review.”

Motion carried.

**Canon remains canon.**