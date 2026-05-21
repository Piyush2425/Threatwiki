# Berserk Bear, Dragonfly 2.0

## Aliases
- Berserk Bear
- Dragonfly 2.0
- Dymalloy
- G0074

## Description
Dragonfly 2.0 is a suspected Russian group that has targeted government entities and multiple U.S. critical infrastructure sectors since at least March 2016. There is debate over the extent of overlap between Dragonfly 2.0 and {{Energetic Bear, Dragonfly}}, but there is sufficient evidence to lead to these being tracked as two separate groups.

## Motivation
- Sabotage and destruction

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [Impacket](../tools/impacket.md) (used by 17 threat actors)
- [Goodor](../tools/goodor.md) (used by 2 threat actors)
- [Karagany](../tools/karagany.md) (used by 2 threat actors)
- [Phishery](../tools/phishery.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[Living off the Land](../tools/living-off-the-land.md)**: used by **58** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [BlackTech, Circuit Panda, Radio Panda](../actors/blacktech-circuit-panda-radio-panda.md)
  - [Bronze Highland](../actors/bronze-highland.md)
  - +49 more groups
- **[Impacket](../tools/impacket.md)**: used by **17** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [Cadet Blizzard](../actors/cadet-blizzard.md)
  - [DEV-0270, Nemesis Kitten](../actors/dev-0270-nemesis-kitten.md)
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
  - [LightBasin](../actors/lightbasin.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Operation Ghostwriter](../actors/operation-ghostwriter.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - +8 more groups
- **[Goodor](../tools/goodor.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
- **[Karagany](../tools/karagany.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
- **[Phishery](../tools/phishery.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [DarkHydrus, LazyMeerkat](../actors/darkhydrus-lazymeerkat.md)

## Related Groups
- None

## Operations
- {'date': '2015-12', 'activity': 'Symantec has evidence indicating that the Dragonfly 2.0 campaign has been underway since at least December 2015 and has identified a distinct increase in activity in 2017.\nhttps://www.symantec.com/blogs/threat-intelligence/dragonfly-energy-sector-cyber-attacks'}
- {'date': '2017-05', 'activity': 'Attack on nuclear facilities in the US\nSince May, hackers have been penetrating the computer networks of companies that operate nuclear power stations and other energy facilities, as well as manufacturing plants in the United States and other countries.\nAmong the companies targeted was the Wolf Creek Nuclear Operating Corporation, which runs a nuclear power plant near Burlington, Kan., according to security consultants and an urgent joint report issued by the Department of Homeland Security and the Federal Bureau of Investigation last week.\nhttps://www.nytimes.com/2017/07/06/technology/nuclear-plant-hack-report.html\nhttp://fortune.com/2017/09/06/hack-energy-grid-symantec/'}
- {'date': '2017-05', 'activity': 'Attacks on critical infrastructure and energy companies around the world\nSince at least May 2017, Talos has observed attackers targeting critical infrastructure and energy companies around the world, primarily in Europe and the United States. These attacks target both the critical infrastructure providers, and the vendors those providers use to deliver critical services. Attacks on critical infrastructure are not a new concern for security researchers, as adversaries are keen to understand critical infrastructure ICS networks for reasons unknown, but surely nefarious.\nhttps://blog.talosintelligence.com/2017/07/template-injection.html\nhttps://www.us-cert.gov/ncas/alerts/TA18-074A'}

## Countries
- Russia

## Sectors
- Energy

## References
- https://www.symantec.com/blogs/threat-intelligence/dragonfly-energy-sector-cyber-attacks

## Graph Relationships
- USES -> tool: `goodor`
- USES -> tool: `impacket`
- USES -> tool: `karagany`
- USES -> tool: `phishery`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2015-12-activity-symantec-has-evidence-indicating-that-the-dragonfly-2-0-campa-a8ede64557ca`
- RELATED_TO -> operation: `date-2017-05-activity-attack-on-nuclear-facilities-in-the-us-nsince-may-hackers-hav-edfff150bb63`
- RELATED_TO -> operation: `date-2017-05-activity-attacks-on-critical-infrastructure-and-energy-companies-aroun-17dc19981c97`
- TARGETS -> sector: `energy`
- OPERATES_IN -> country: `russia`

