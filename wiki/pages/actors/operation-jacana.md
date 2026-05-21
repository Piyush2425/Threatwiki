# Operation Jacana

## Aliases
- None

## Description
(ESET) In February 2023, ESET researchers detected a spearphishing campaign targeting a governmental entity in Guyana. While we haven’t been able to link the campaign, which we named Operation Jacana, to any specific APT group, we believe with medium confidence that a China-aligned threat group is behind this incident.

In the attack, the operators used a previously undocumented C++ backdoor that can exfiltrate files, manipulate Windows registry keys, execute CMD commands, and more. We named the backdoor DinodasRAT based on the victim identifier it sends to its C&C: the string always begins with Din, which reminded us of the hobbit Dinodas from the Lord of the Rings.

## Motivation
- Information theft and espionage

## Known Tools
- [PlugX](../tools/plugx.md) (used by 39 threat actors)
- [Impacket](../tools/impacket.md) (used by 17 threat actors)
- [SoftEther VPN](../tools/softether-vpn.md) (used by 5 threat actors)
- [DinodasRAT](../tools/dinodasrat.md) (used by 2 threat actors)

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
- **[Impacket](../tools/impacket.md)**: used by **17** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [Cadet Blizzard](../actors/cadet-blizzard.md)
  - [DEV-0270, Nemesis Kitten](../actors/dev-0270-nemesis-kitten.md)
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
  - [LightBasin](../actors/lightbasin.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Operation Ghostwriter](../actors/operation-ghostwriter.md)
  - +8 more groups
- **[SoftEther VPN](../tools/softether-vpn.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Gallium](../actors/gallium.md)
  - [Hydrochasma](../actors/hydrochasma.md)
  - [ToddyCat](../actors/toddycat.md)
- **[DinodasRAT](../tools/dinodasrat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Earth Krahang](../actors/earth-krahang.md)

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- None

## References
- https://www.welivesecurity.com/en/eset-research/operation-jacana-spying-guyana-entity/

## Graph Relationships
- USES -> tool: `dinodasrat`
- USES -> tool: `impacket`
- USES -> tool: `plugx`
- USES -> tool: `softether-vpn`
- OPERATES_IN -> country: `china`

