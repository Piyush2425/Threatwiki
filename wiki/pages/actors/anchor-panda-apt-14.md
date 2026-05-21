# Anchor Panda, APT 14

## Aliases
- Anchor Panda
- APT 14
- Aluminum
- QAZTeam

## Description
(CrowdStrike) Anchor Panda is an adversary that CrowdStrike has tracked extensively over the last year targeting both civilian and military maritime operations in the green/brown water regions primarily in the area of operations of the South Sea Fleet of the PLA Navy. In addition to maritime operations in this region, Anchor Panda also heavily targeted western companies in the US, Germany, Sweden, the UK, and Australia, and other countries involved in maritime satellite systems, aerospace companies, and defense contractors.

Not surprisingly, embassies and diplomatic missions in the region, foreign intelligence services, and foreign governments with space programs were also targeted.

## Motivation
- Information theft and espionage

## Known Tools
- [Gh0st RAT](../tools/gh0st-rat.md) (used by 25 threat actors)
- [Poison Ivy](../tools/poison-ivy.md) (used by 25 threat actors)
- [Torn RAT](../tools/torn-rat.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Gh0st RAT](../tools/gh0st-rat.md)**: used by **25** threat actors.
  Other groups using this tool:
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 18, Dynamite Panda, Wekby](../actors/apt-18-dynamite-panda-wekby.md)
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Dust Storm](../actors/dust-storm.md)
  - [Earth Berberoka](../actors/earth-berberoka.md)
  - +16 more groups
- **[Poison Ivy](../tools/poison-ivy.md)**: used by **25** threat actors.
  Other groups using this tool:
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 6](../actors/apt-6.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Bookworm](../actors/bookworm.md)
  - [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
  - [DragonOK](../actors/dragonok.md)
  - [Dust Storm](../actors/dust-storm.md)
  - +16 more groups
- **[Torn RAT](../tools/torn-rat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Aerospace
- Defense
- Engineering
- Government
- Industrial
- NGOs in the green/brown water regions primarily in the area of operations of the South Sea Fleet of the PLA Navy

## References
- https://www.crowdstrike.com/blog/whois-anchor-panda/

## Graph Relationships
- USES -> tool: `gh0st-rat`
- USES -> tool: `poison-ivy`
- USES -> tool: `torn-rat`
- TARGETS -> sector: `aerospace`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `engineering`
- TARGETS -> sector: `government`
- TARGETS -> sector: `industrial`
- TARGETS -> sector: `ngos-in-the-green-brown-water-regions-primarily-in-the-area-of-operations-of-the-so-e19f439e73de`
- OPERATES_IN -> country: `china`

