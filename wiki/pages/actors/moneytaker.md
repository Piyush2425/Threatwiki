# MoneyTaker

## Aliases
- None

## Description
(Group-IB) In less than two years, this group has conducted over 20 successful attacks on financial institutions and legal firms in the USA, UK and Russia. The group has primarily been targeting card processing systems, including the AWS CBR (Russian Interbank System) and purportedly SWIFT (US). Given the wide usage of STAR in LATAM, financial institutions in LATAM could have particular exposure to a potential interest from the MoneyTaker group.

Although the group has been successful at targeting a number of banks in different countries, to date, they have gone unreported. In addition to banks, the MoneyTaker group has attacked law firms and also financial software vendors. In total, Group-IB has confirmed 20 companies as MoneyTaker victims, with 16 attacks on US organizations, 3 attacks on Russian banks and 1 in the UK.

## Motivation
- Financial crime

## Known Tools
- [Metasploit](../tools/metasploit.md) (used by 9 threat actors)
- [Citadel](../tools/citadel.md) (used by 2 threat actors)
- [Kronos](../tools/kronos.md) (used by 1 threat actors)
- [MoneyTaker](../tools/moneytaker.md) (used by 1 threat actors)
- [Screenshotter](../tools/screenshotter.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Metasploit](../tools/metasploit.md)**: used by **9** threat actors.
  Other groups using this tool:
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Dalbit](../actors/dalbit.md)
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Harvester](../actors/harvester.md)
  - [Indrik Spider](../actors/indrik-spider.md)
  - [OPERA1ER](../actors/opera1er.md)
  - [Sprite Spider, Gold Dupont](../actors/sprite-spider-gold-dupont.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
- **[Citadel](../tools/citadel.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Retefe Gang, Operation Emmental](../actors/retefe-gang-operation-emmental.md)
- **[Kronos](../tools/kronos.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MoneyTaker](../tools/moneytaker.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Screenshotter](../tools/screenshotter.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Russia

## Sectors
- Financial

## References
- https://www.group-ib.com/blog/moneytaker

## Graph Relationships
- USES -> tool: `citadel`
- USES -> tool: `kronos`
- USES -> tool: `metasploit`
- USES -> tool: `moneytaker`
- USES -> tool: `screenshotter`
- TARGETS -> sector: `financial`
- OPERATES_IN -> country: `russia`

