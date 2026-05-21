# IAmTheKing

## Aliases
- None

## Description
(Kaspersky) On October 1, 2020, the DHS CISA agency released information about a malware family called SlothfulMedia, which they attribute to a sophisticated threat actor. We have been tracking this set of activity through our private reporting service, and we would like to provide the community with additional context.

In June 2018, we published the first report on a new cluster of activities that we named IAmTheKing, based on malware strings discovered in a malware sample from an unknown family. Amusingly, other strings present inside of it invited “kapasiky antivirus” to “leave [them] alone”.

## Motivation
- Information theft and espionage

## Known Tools
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [PsExec](../tools/psexec.md) (used by 31 threat actors)
- [ProcDump](../tools/procdump.md) (used by 19 threat actors)
- [LaZagne](../tools/lazagne.md) (used by 15 threat actors)
- [JackOfHearts](../tools/jackofhearts.md) (used by 1 threat actors)
- [KingOfHearts](../tools/kingofhearts.md) (used by 1 threat actors)
- [QueenOfClubs](../tools/queenofclubs.md) (used by 1 threat actors)
- [QueenOfHearts](../tools/queenofhearts.md) (used by 1 threat actors)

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
- **[PsExec](../tools/psexec.md)**: used by **31** threat actors.
  Other groups using this tool:
  - [Allanite](../actors/allanite.md)
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Boss Spider, Gold Lowell](../actors/boss-spider-gold-lowell.md)
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
  - [CostaRicto](../actors/costaricto.md)
  - [Dalbit](../actors/dalbit.md)
  - +22 more groups
- **[ProcDump](../tools/procdump.md)**: used by **19** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
  - [Dalbit](../actors/dalbit.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [FIN13](../actors/fin13.md)
  - [Goblin Panda, Cycldek, Conimes](../actors/goblin-panda-cycldek-conimes.md)
  - [Hydrochasma](../actors/hydrochasma.md)
  - +10 more groups
- **[LaZagne](../tools/lazagne.md)**: used by **15** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Evilnum](../actors/evilnum.md)
  - [Gallium](../actors/gallium.md)
  - [Gangnam Industrial Style](../actors/gangnam-industrial-style.md)
  - [Leafminer, Raspite](../actors/leafminer-raspite.md)
  - [MuddyWater, Seedworm, TEMP.Zagros, Static Kitten](../actors/muddywater-seedworm-temp-zagros-static-kitten.md)
  - +6 more groups
- **[JackOfHearts](../tools/jackofhearts.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[KingOfHearts](../tools/kingofhearts.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[QueenOfClubs](../tools/queenofclubs.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[QueenOfHearts](../tools/queenofhearts.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Russia

## Sectors
- Defense
- Education
- Energy
- Government

## References
- https://securelist.com/iamtheking-and-the-slothfulmedia-malware-family/99000/

## Graph Relationships
- USES -> tool: `jackofhearts`
- USES -> tool: `kingofhearts`
- USES -> tool: `lazagne`
- USES -> tool: `mimikatz`
- USES -> tool: `procdump`
- USES -> tool: `psexec`
- USES -> tool: `queenofclubs`
- USES -> tool: `queenofhearts`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `education`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `russia`

