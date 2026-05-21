# Vendetta, TA2719

## Aliases
- Vendetta
- TA2719

## Description
(Qihoo 360) Starting in April this year, 360 Baize Lab intercepted a large number of attack samples from an unknown hacker organization. The hacker organization sent a phishing email to the victim by forging a police station investigation letter, COVID-19 detection notice, etc. Through the backdoor virus to control the victim’s machine, steal valuable sensitive data related to the target.

(Proofpoint) In late March 2020, Proofpoint researchers began tracking a new actor with a penchant for using NanoCore and later AsyncRAT, popular commodity remote access trojans (RATs). Dubbed TA2719 by Proofpoint, the actor uses localized lures with colorful images that impersonate local banks, law enforcement, and shipping services. To date, Proofpoint has observed this actor send low volume campaigns to recipients in Austria, Chile, Greece, Hungary, Italy, North Macedonia, Netherlands, Spain, Sweden, Taiwan, United States, and Uruguay.

## Motivation
- Information theft and espionage

## Known Tools
- [RemcosRAT](../tools/remcosrat.md) (used by 12 threat actors)
- [AsyncRAT](../tools/asyncrat.md) (used by 10 threat actors)
- [NanoCore RAT](../tools/nanocore-rat.md) (used by 8 threat actors)
- [ReZer0](../tools/rezer0.md) (used by 1 threat actors)
- [RoboSki](../tools/roboski.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[RemcosRAT](../tools/remcosrat.md)**: used by **12** threat actors.
  Other groups using this tool:
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Gamaredon Group](../actors/gamaredon-group.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - [OPERA1ER](../actors/opera1er.md)
  - [Operation Comando](../actors/operation-comando.md)
  - [Operation Spalax](../actors/operation-spalax.md)
  - +3 more groups
- **[AsyncRAT](../tools/asyncrat.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [Blind Eagle](../actors/blind-eagle.md)
  - [CoralRaider](../actors/coralraider.md)
  - [Earth Berberoka](../actors/earth-berberoka.md)
  - [Operation Comando](../actors/operation-comando.md)
  - [Operation Layover](../actors/operation-layover.md)
  - [Operation LiberalFace, MirrorFace](../actors/operation-liberalface-mirrorface.md)
  - [Operation Spalax](../actors/operation-spalax.md)
  - [TA2541](../actors/ta2541.md)
  - +1 more groups
- **[NanoCore RAT](../tools/nanocore-rat.md)**: used by **8** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Group5](../actors/group5.md)
  - [Operation Comando](../actors/operation-comando.md)
  - [RevengeHotels](../actors/revengehotels.md)
  - [TA2722](../actors/ta2722.md)
- **[ReZer0](../tools/rezer0.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[RoboSki](../tools/roboski.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Turkey

## Sectors
- None

## References
- https://blog.360totalsecurity.com/en/vendetta-new-threat-actor-from-europe/
- https://www.proofpoint.com/us/blog/threat-insight/threat-actor-profile-ta2719-uses-colorful-lures-deliver-rats-local-languages

## Graph Relationships
- USES -> tool: `asyncrat`
- USES -> tool: `nanocore-rat`
- USES -> tool: `remcosrat`
- USES -> tool: `rezer0`
- USES -> tool: `roboski`
- OPERATES_IN -> country: `turkey`

