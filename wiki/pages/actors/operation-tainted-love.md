# Operation Tainted Love

## Aliases
- None

## Description
(SentinelLabs) In Q1 of 2023, SentinelLabs observed initial phases of attacks against telecommunication providers in the Middle East.

We assess that this activity represents an evolution of tooling associated with Operation Soft Cell.

While it is highly likely that the threat actor is a Chinese cyberespionage group in the nexus of {{Gallium}} and {{APT 41}}, the exact grouping remains unclear.

SentinelLabs observed the use of a well-maintained, versioned credential theft capability and a new dropper mechanism indicative of an ongoing development effort by a highly-motivated threat actor with specific tasking requirements.

## Motivation
- Information theft and espionage

## Known Tools
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [mim221](../tools/mim221.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[Mimikatz](../tools/mimikatz.md)**: used by **62** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Boss Spider, Gold Lowell](../actors/boss-spider-gold-lowell.md)
  - +53 more groups
- **[mim221](../tools/mim221.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Operation Digital Eye](../actors/operation-digital-eye.md)

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Telecommunications

## References
- https://www.sentinelone.com/labs/operation-tainted-love-chinese-apts-target-telcos-in-new-attacks/

## Graph Relationships
- USES -> tool: `mim221`
- USES -> tool: `mimikatz`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

