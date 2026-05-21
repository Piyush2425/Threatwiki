# DEV-0270, Nemesis Kitten

## Aliases
- DEV-0270
- Nemesis Kitten
- DireFate
- Yellow Dev 23
- Yellow Dev 24
- Lord Nemesis

## Description
A subgroup of {{Magic Hound, APT 35, Cobalt Illusion, Charming Kitten}}.

(Microsoft) Microsoft threat intelligence teams have been tracking multiple ransomware campaigns and have tied these attacks to DEV-0270, also known as Nemesis Kitten, a sub-group of Iranian actor PHOSPHORUS. Microsoft assesses with moderate confidence that DEV-0270 conducts malicious network operations, including widespread vulnerability scanning, on behalf of the government of Iran. However, judging from their geographic and sectoral targeting, which often lacked a strategic value for the regime, we assess with low confidence that some of DEV-0270’s ransomware attacks are a form of moonlighting for personal or company-specific revenue generation.

## Motivation
- Financial gain

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [Impacket](../tools/impacket.md) (used by 17 threat actors)
- [WmiExec](../tools/wmiexec.md) (used by 3 threat actors)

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
- **[Impacket](../tools/impacket.md)**: used by **17** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [Cadet Blizzard](../actors/cadet-blizzard.md)
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
  - [LightBasin](../actors/lightbasin.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Operation Ghostwriter](../actors/operation-ghostwriter.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - +8 more groups
- **[WmiExec](../tools/wmiexec.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)

## Related Groups
- None

## Operations
- {'date': '2023-11', 'activity': 'Lord Nemesis Strikes: Supply Chain Attack on the Israeli Academic Sector\nhttps://op-c.net/blog/lord-nemesis-strikes-supply-chain-attack-on-the-israeli-academic-sector/'}

## Countries
- Iran

## Sectors
- None

## References
- https://www.microsoft.com/security/blog/2022/09/07/profiling-dev-0270-phosphorus-ransomware-operations/

## Graph Relationships
- USES -> tool: `impacket`
- USES -> tool: `wmiexec`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2023-11-activity-lord-nemesis-strikes-supply-chain-attack-on-the-israeli-acade-95636f30b280`
- OPERATES_IN -> country: `iran`

