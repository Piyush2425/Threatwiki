# Wassonite

## Aliases
- None

## Description
(Dragos) Dragos identified the WASSONITE activity group following a malware intrusion at the Kudankulam Nuclear Power Plant (KKNPP) nuclear facility in India. After further investigation, Dragos observed WASSONITE tools and behaviors targeting multiple industrial control system (ICS) entities including electric generation, nuclear energy, manufacturing, and organizations involved in space-centric research. WASSONITE has been active since at least 2018.

WASSONITE targeting focuses on Asian entities, largely in India, as well as possibly Japan and South Korea. At this time, WASSONITE does not appear to have an ICS-specific disruptive or destructive capability. All the activity represents Stage 1 ICS kill-chain: access operations within IT networks.

WASSONITE operations rely on deploying DTrack malware for remote access to victim machines, capturing credentials via Mimikatz and publicly available tools, and utilizing system tools to transfer files and move laterally within the enterprise system. Researchers first disclosed DTrack in late September 2019, and identified the tool targeting Indian financial institutions and research centers. DTrack is loosely connected to an earlier observed malware family, ATMDTrack, used for robbing ATM machines.

Third-party security firms associate DTrack and its related malware to the {{Lazarus Group, Hidden Cobra, Labyrinth Chollima}}. Dragos also associates the activity group {{Covellite}} to Lazarus Group. However, while COVELLITE is also linked to broader Lazarus activity, this group leveraged substantially different capabilities and infrastructure to pursue a target set that does not overlap with observed WASSONITE activity.

## Motivation
- Information theft and espionage

## Known Tools
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [Dtrack](../tools/dtrack.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[Mimikatz](../tools/mimikatz.md)**: used by **62** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Boss Spider, Gold Lowell](../actors/boss-spider-gold-lowell.md)
  - +53 more groups
- **[Dtrack](../tools/dtrack.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Lazarus Group, Hidden Cobra, Labyrinth Chollima](../actors/lazarus-group-hidden-cobra-labyrinth-chollima.md)

## Related Groups
- None

## Operations
- {'date': '2019-10', 'activity': 'Breach of the Kudankulam Nuclear Power Plant\nhttps://www.zdnet.com/article/confirmed-north-korean-malware-found-on-indian-nuclear-plants-network/'}

## Countries
- North Korea

## Sectors
- Energy
- Oil and gas
- Manufacturing
- Research

## References
- https://dragos.com/resource/wassonite/

## Graph Relationships
- USES -> tool: `dtrack`
- USES -> tool: `mimikatz`
- RELATED_TO -> operation: `date-2019-10-activity-breach-of-the-kudankulam-nuclear-power-plant-nhttps-www-zdnet-27047d722e3b`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `oil-and-gas`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `research`
- OPERATES_IN -> country: `north-korea`

