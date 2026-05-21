# OilAlpha

## Aliases
- TAG-41
- TAG-62

## Description
(Recorded Future) Since May 2022, Insikt Group has tracked an ongoing campaign by a threat group which is highly likely to have targeted entities associated with the non-governmental, media, international humanitarian, and development sectors. It is almost certain that the entities targeted shared an interest in Yemen, security, humanitarian aid, and reconstruction matters. It is highly likely that OilAlpha threat actors were involved in espionage activity, as handheld devices were targeted with remote access tools (RATs) like SpyNote and SpyMax. Our assessment of the victimology suggests that the majority of the targeted entities were Arabic-language speakers and operated Android devices.

## Motivation
- Information theft and espionage

## Known Tools
- [njRAT](../tools/njrat.md) (used by 22 threat actors)
- [SpyNote RAT](../tools/spynote-rat.md) (used by 4 threat actors)
- [SpyMax](../tools/spymax.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[njRAT](../tools/njrat.md)**: used by **22** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Goldmouse, APT-C-27](../actors/goldmouse-apt-c-27.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Group5](../actors/group5.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - +13 more groups
- **[SpyNote RAT](../tools/spynote-rat.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
  - [Pat Bear, APT-C-37](../actors/pat-bear-apt-c-37.md)
  - [Syrian Electronic Army (SEA), Deadeye Jackal](../actors/syrian-electronic-army-sea-deadeye-jackal.md)
- **[SpyMax](../tools/spymax.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Yemen

## Sectors
- None

## References
- https://go.recordedfuture.com/hubfs/reports/cta-2023-0516.pdf

## Graph Relationships
- USES -> tool: `njrat`
- USES -> tool: `spymax`
- USES -> tool: `spynote-rat`
- OPERATES_IN -> country: `yemen`

