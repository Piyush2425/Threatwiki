# YoroTrooper

## Aliases
- Silent Lynx

## Description
(Talos) Cisco Talos has identified a new threat actor, which we are naming “YoroTrooper,” that has been running several successful espionage campaigns since at least June 2022.

YoroTrooper’s main targets are government or energy organizations in Azerbaijan, Tajikistan, Kyrgyzstan and other Commonwealth of Independent States (CIS), based on our analysis. We also observed YoroTrooper compromise accounts from at least two international organizations: a critical European Union (EU) health care agency and the World Intellectual Property Organization (WIPO). Successful compromises also included Embassies of European countries including Azerbaijan and Turkmenistan. We assess the actor also likely targets other organizations across Europe and Turkish (Türkiye) government agencies.

Information stolen from successful compromises include credentials from multiple applications, browser histories & cookies, system information and screenshots.

## Motivation
- Information theft and espionage

## Known Tools
- [Meterpreter](../tools/meterpreter.md) (used by 10 threat actors)
- [Warzone RAT](../tools/warzone-rat.md) (used by 6 threat actors)
- [Loda](../tools/loda.md) (used by 2 threat actors)
- [Stink](../tools/stink.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Meterpreter](../tools/meterpreter.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [FIN11](../actors/fin11.md)
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
  - [FIN7](../actors/fin7.md)
  - [GCMAN](../actors/gcman.md)
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
  - [Silence, Contract Crew](../actors/silence-contract-crew.md)
  - [Tomiris](../actors/tomiris.md)
  - +1 more groups
- **[Warzone RAT](../tools/warzone-rat.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Operation Armor Piercer](../actors/operation-armor-piercer.md)
  - [Sandworm Team, Iron Viking, Voodoo Bear](../actors/sandworm-team-iron-viking-voodoo-bear.md)
  - [Tomiris](../actors/tomiris.md)
- **[Loda](../tools/loda.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TA558](../actors/ta558.md)
- **[Stink](../tools/stink.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Kazakhstan

## Sectors
- Energy
- Financial
- Government

## References
- https://blog.talosintelligence.com/yorotrooper-espionage-campaign-cis-turkey-europe/
- https://blog.talosintelligence.com/attributing-yorotrooper/
- https://www.seqrite.com/blog/silent-lynx-apt-targeting-central-asian-entities/

## Graph Relationships
- USES -> tool: `loda`
- USES -> tool: `meterpreter`
- USES -> tool: `stink`
- USES -> tool: `warzone-rat`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `kazakhstan`

