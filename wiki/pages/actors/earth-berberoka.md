# Earth Berberoka

## Aliases
- GamblingPuppet

## Description
(Trend Micro) We recently discovered a new advanced persistent threat (APT) group that we have dubbed Earth Berberoka (aka GamblingPuppet). Based on our analysis, this group targets gambling websites. Our investigation has also uncovered that Earth Berberoka targets the Windows, Linux, and macOS platforms, and uses malware families that have been historically attributed to Chinese-speaking individuals.

## Motivation
- Information theft and espionage

## Known Tools
- [PlugX](../tools/plugx.md) (used by 39 threat actors)
- [Gh0st RAT](../tools/gh0st-rat.md) (used by 25 threat actors)
- [AsyncRAT](../tools/asyncrat.md) (used by 10 threat actors)
- [QuasarRAT](../tools/quasarrat.md) (used by 10 threat actors)
- [Trochilus RAT](../tools/trochilus-rat.md) (used by 5 threat actors)
- [oRAT](../tools/orat.md) (used by 2 threat actors)
- [PuppetLoader](../tools/puppetloader.md) (used by 1 threat actors)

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
- **[AsyncRAT](../tools/asyncrat.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [Blind Eagle](../actors/blind-eagle.md)
  - [CoralRaider](../actors/coralraider.md)
  - [Operation Comando](../actors/operation-comando.md)
  - [Operation Layover](../actors/operation-layover.md)
  - [Operation LiberalFace, MirrorFace](../actors/operation-liberalface-mirrorface.md)
  - [Operation Spalax](../actors/operation-spalax.md)
  - [TA2541](../actors/ta2541.md)
  - [TA558](../actors/ta558.md)
  - +1 more groups
- **[QuasarRAT](../tools/quasarrat.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Gallium](../actors/gallium.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - [Molerats, Extreme Jackal, Gaza Cybergang](../actors/molerats-extreme-jackal-gaza-cybergang.md)
  - [Patchwork, Dropping Elephant](../actors/patchwork-dropping-elephant.md)
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
  - +1 more groups
- **[Trochilus RAT](../tools/trochilus-rat.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [Nightshade Panda, APT 9, Group 27](../actors/nightshade-panda-apt-9-group-27.md)
  - [Space Pirates](../actors/space-pirates.md)
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
- **[oRAT](../tools/orat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
- **[PuppetLoader](../tools/puppetloader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Casinos and Gambling

## References
- https://www.trendmicro.com/en_us/research/22/d/new-apt-group-earth-berberoka-targets-gambling-websites-with-old.html

## Graph Relationships
- USES -> tool: `asyncrat`
- USES -> tool: `gh0st-rat`
- USES -> tool: `orat`
- USES -> tool: `plugx`
- USES -> tool: `puppetloader`
- USES -> tool: `quasarrat`
- USES -> tool: `trochilus-rat`
- TARGETS -> sector: `casinos-and-gambling`
- OPERATES_IN -> country: `china`

