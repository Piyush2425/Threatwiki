# Roaming Tiger

## Aliases
- Rotten Tomato
- CTG-7273
- Bronze Woodland

## Description
(Palo Alto) In late 2014, ESET presented an attack campaign that had been observed over a period of time targeting Russia and other Russian speaking nations, dubbed “Roaming Tiger”. The attack was found to heavily rely on RTF exploits and at the time, thought to make use of the PlugX malware family.

## Motivation
- Information theft and espionage

## Known Tools
- [PlugX](../tools/plugx.md) (used by 39 threat actors)
- [Gh0st RAT](../tools/gh0st-rat.md) (used by 25 threat actors)
- [BBSRAT](../tools/bbsrat.md) (used by 2 threat actors)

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
- **[Gh0st RAT](../tools/gh0st-rat.md)**: used by **25** threat actors.
  Other groups using this tool:
  - [Anchor Panda, APT 14](../actors/anchor-panda-apt-14.md)
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 18, Dynamite Panda, Wekby](../actors/apt-18-dynamite-panda-wekby.md)
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Dust Storm](../actors/dust-storm.md)
  - +16 more groups
- **[BBSRAT](../tools/bbsrat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Vicious Panda](../actors/vicious-panda.md)

## Related Groups
- None

## Operations
- {'date': '2015-08', 'activity': 'https://unit42.paloaltonetworks.com/bbsrat-attacks-targeting-russian-organizations-linked-to-roaming-tiger/'}

## Countries
- China

## Sectors
- None

## References
- http://2014.zeronights.org/assets/files/slides/roaming_tiger_zeronights_2014.pdf

## Graph Relationships
- USES -> tool: `bbsrat`
- USES -> tool: `gh0st-rat`
- USES -> tool: `plugx`
- RELATED_TO -> operation: `date-2015-08-activity-https-unit42-paloaltonetworks-com-bbsrat-attacks-targeting-ru-d5e09f0340f8`
- OPERATES_IN -> country: `china`

