# Velvet Ant

## Aliases
- None

## Description
(Sygnia) Velvet Ant is a sophisticated and innovative threat actor. The investigation confirmed the threat actor maintained a prolonged presence in the organization’s on–premises network for about three years. The overall goal behind this campaign was to maintain access to the target network for espionage.
The threat actor achieved remarkable persistence by establishing and maintaining multiple footholds within the victim company’s environment. One of the mechanisms utilized for persistence was a legacy F5 BIG-IP appliance, which was exposed to the internet and which the threat actor leveraged as an internal Command and Control (C&C).
After one foothold was discovered and remediated, the threat actor swiftly pivoted to another, demonstrating agility and adaptability in evading detection.
The threat actor exploited various entry points across the victim’s network infrastructure, indicating a comprehensive understanding of the target’s environment.

## Motivation
- Information theft and espionage

## Known Tools
- [PlugX](../tools/plugx.md) (used by 39 threat actors)
- [ShadowPad Winnti](../tools/shadowpad-winnti.md) (used by 14 threat actors)
- [EarthWorm](../tools/earthworm.md) (used by 6 threat actors)
- [ESRDE](../tools/esrde.md) (used by 1 threat actors)
- [VELVETSTING](../tools/velvetsting.md) (used by 1 threat actors)
- [VELVETTAP](../tools/velvettap.md) (used by 1 threat actors)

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
- **[ShadowPad Winnti](../tools/shadowpad-winnti.md)**: used by **14** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Earth Krahang](../actors/earth-krahang.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Icefog, Dagger Panda](../actors/icefog-dagger-panda.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [RedEcho](../actors/redecho.md)
  - [RedFoxtrot](../actors/redfoxtrot.md)
  - +5 more groups
- **[EarthWorm](../tools/earthworm.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [Calypso](../actors/calypso.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Ke3chang, Vixen Panda, APT 15, GREF, Playful Dragon](../actors/ke3chang-vixen-panda-apt-15-gref-playful-dragon.md)
  - [Worok](../actors/worok.md)
- **[ESRDE](../tools/esrde.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[VELVETSTING](../tools/velvetsting.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[VELVETTAP](../tools/velvettap.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2024-07', 'activity': 'China-Nexus Threat Group ‘Velvet Ant’ Exploits Cisco Zero-Day (CVE-2024-20399) to Compromise Nexus Switch Devices – Advisory for Mitigation and Response\nhttps://www.sygnia.co/threat-reports-and-advisories/china-nexus-threat-group-velvet-ant-exploits-cisco-0-day/\nhttps://www.sygnia.co/blog/china-threat-group-velvet-ant-cisco-zero-day/'}

## Countries
- China

## Sectors
- None

## References
- https://www.sygnia.co/blog/china-nexus-threat-group-velvet-ant/

## Graph Relationships
- USES -> tool: `earthworm`
- USES -> tool: `esrde`
- USES -> tool: `plugx`
- USES -> tool: `shadowpad-winnti`
- USES -> tool: `velvetsting`
- USES -> tool: `velvettap`
- RELATED_TO -> operation: `date-2024-07-activity-china-nexus-threat-group-velvet-ant-exploits-cisco-zero-day-c-994cebbfec44`
- OPERATES_IN -> country: `china`

