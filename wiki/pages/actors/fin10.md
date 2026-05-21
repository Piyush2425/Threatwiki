# FIN10

## Aliases
- G0051

## Description
(FireEye) FireEye has observed multiple targeted intrusions occurring in North America — predominately in Canada — dating back to at least 2013 and continuing through at least 2016, in which the attacker(s) have compromised organizations’ networks and sought to monetize this illicit access by exfiltrating sensitive data and extorting victim organizations. In some cases, when the extortion demand was not met, the attacker(s) destroyed production Windows systems by deleting critical operating system files and then shutting down the impacted systems. Based on near parallel TTPs used by the attacker(s) across these targeted intrusions, we believe these clusters of activity are linked to a single, previously unobserved actor or group that we have dubbed FIN10.

## Motivation
- Financial crime

## Known Tools
- [EmpireProject](../tools/empireproject.md) (used by 10 threat actors)
- [KOMPROGO](../tools/komprogo.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[EmpireProject](../tools/empireproject.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [CopyKittens, Slayer Kitten](../actors/copykittens-slayer-kitten.md)
  - [Indrik Spider](../actors/indrik-spider.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - [LockBit Gang](../actors/lockbit-gang.md)
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
  - +1 more groups
- **[KOMPROGO](../tools/komprogo.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Casinos and Gambling
- Mining

## References
- https://www2.fireeye.com/rs/848-DID-242/images/rpt-fin10.pdf

## Graph Relationships
- USES -> tool: `empireproject`
- USES -> tool: `komprogo`
- TARGETS -> sector: `casinos-and-gambling`
- TARGETS -> sector: `mining`
- OPERATES_IN -> country: `unknown`

