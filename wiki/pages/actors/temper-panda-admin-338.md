# Temper Panda, admin@338

## Aliases
- Temper Panda
- admin@338
- Team338
- Magnesium
- G0018

## Description
(FireEye) The threat group has previously used newsworthy events as lures to deliver malware. They have largely targeted organizations involved in financial, economic and trade policy, typically using publicly available RATs such as Poison Ivy, as well some non-public backdoors.

The group started targeting Hong Kong media companies, probably in response to political and economic challenges in Hong Kong and China. The threat group’s latest activity coincided with the announcement of criminal charges against democracy activists. During the past 12 months, Chinese authorities have faced several challenges, including large-scale protests in Hong Kong in late 2014, the precipitous decline in the stock market in mid-2015, and the massive industrial explosion in Tianjin in August 2015. In Hong Kong, the pro-democracy movement persists, and the government recently denied a professor a post because of his links to a pro-democracy leader.

## Motivation
- Information theft and espionage

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [Poison Ivy](../tools/poison-ivy.md) (used by 25 threat actors)
- [Bozok](../tools/bozok.md) (used by 3 threat actors)
- [BUBBLEWRAP](../tools/bubblewrap.md) (used by 1 threat actors)
- [LOWBALL](../tools/lowball.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Living off the Land](../tools/living-off-the-land.md)**: used by **58** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [BlackTech, Circuit Panda, Radio Panda](../actors/blacktech-circuit-panda-radio-panda.md)
  - +49 more groups
- **[Poison Ivy](../tools/poison-ivy.md)**: used by **25** threat actors.
  Other groups using this tool:
  - [Anchor Panda, APT 14](../actors/anchor-panda-apt-14.md)
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 6](../actors/apt-6.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Bookworm](../actors/bookworm.md)
  - [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
  - [DragonOK](../actors/dragonok.md)
  - +16 more groups
- **[Bozok](../tools/bozok.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Patchwork, Dropping Elephant](../actors/patchwork-dropping-elephant.md)
  - [Transparent Tribe, APT 36](../actors/transparent-tribe-apt-36.md)
- **[BUBBLEWRAP](../tools/bubblewrap.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[LOWBALL](../tools/lowball.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Defense
- Financial
- Government
- Media
- Think Tanks

## References
- https://www.fireeye.com/blog/threat-research/2013/10/know-your-enemy-tracking-a-rapidly-evolving-apt-actor.html
- https://www.fireeye.com/blog/threat-research/2015/11/china-based-threat.html

## Graph Relationships
- USES -> tool: `bozok`
- USES -> tool: `bubblewrap`
- USES -> tool: `lowball`
- USES -> tool: `poison-ivy`
- USES -> tool: `living-off-the-land`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `media`
- TARGETS -> sector: `think-tanks`
- OPERATES_IN -> country: `china`

