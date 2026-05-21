# Samurai Panda

## Aliases
- None

## Description
(CrowdStrike) Samurai Panda is interesting in that their target selection tends to focus on Asia Pacific victims in Japan, the Republic of Korea, and other democratic Asian victims. Beginning in 2009, we’ve observed this actor conduct more than 40 unique campaigns that we’ve identified in the malware configurations’ campaign codes. These codes are often leveraged in the malware used by coordinated targeted attackers to differentiate victims that were successfully compromised from different target sets.

The implant delivered by Samurai Panda uses a typical installation process whereby they:
1. Leverage a spear-phish with an exploit to get control of the execution flow of the targeted application. This file “drops” an XOR-encoded payload that unpacks itself and a configuration file.
2. Next, the implant, which can perform in several different modes, typically will install itself as a service and then begin beaconing out to an adversary-controlled host.
3. If that command-and-control host is online, the malicious service will download and instantiate a backdoor that provides remote access to the attacker, who will see the infected host’s identification information as well as the campaign code.

## Motivation
- Information theft and espionage

## Known Tools
- [PlugX](../tools/plugx.md) (used by 39 threat actors)
- [FormerFirstRAT](../tools/formerfirstrat.md) (used by 5 threat actors)
- [IsSpace](../tools/isspace.md) (used by 2 threat actors)
- [Poldat](../tools/poldat.md) (used by 2 threat actors)
- [Sykipot](../tools/sykipot.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[PlugX](../tools/plugx.md)**: used by **39** threat actors.
  Other groups using this tool:
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Barium](../actors/barium.md)
  - +30 more groups
- **[FormerFirstRAT](../tools/formerfirstrat.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [Bookworm](../actors/bookworm.md)
  - [DragonOK](../actors/dragonok.md)
  - [RedAlpha](../actors/redalpha.md)
  - [Turbine Panda, APT 26, Shell Crew, WebMasters, KungFu Kittens](../actors/turbine-panda-apt-26-shell-crew-webmasters-kungfu-kittens.md)
- **[IsSpace](../tools/isspace.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [DragonOK](../actors/dragonok.md)
- **[Poldat](../tools/poldat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
- **[Sykipot](../tools/sykipot.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [APT 4, Maverick Panda, Wisp Team](../actors/apt-4-maverick-panda-wisp-team.md)

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Defense
- Government

## References
- https://www.crowdstrike.com/blog/whois-samurai-panda/

## Graph Relationships
- USES -> tool: `formerfirstrat`
- USES -> tool: `isspace`
- USES -> tool: `plugx`
- USES -> tool: `poldat`
- USES -> tool: `sykipot`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `china`

