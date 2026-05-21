# DarkUniverse

## Aliases
- None

## Description
(Kaspersky) DarkUniverse is an interesting example of a full cyber-espionage framework used for at least eight years. The malware contains all the necessary modules for collecting all kinds of information about the user and the infected system and appears to be fully developed from scratch. Due to unique code overlaps, we assume with medium confidence that DarkUniverse’s creators were connected with the ItaDuke set of activities. The attackers were resourceful and kept updating their malware during the full lifecycle of their operations, so the observed samples from 2017 are totally different from the initial samples from 2009. The suspension of its operations may be related to the publishing of the ‘Lost in Translation’ leak, or the attackers may simply have decided to switch to more modern approaches and start using more widely available artefacts for their operations.

## Motivation
- Information theft and espionage

## Known Tools
- [dfrgntfs5.sqt](../tools/dfrgntfs5-sqt.md) (used by 1 threat actors)
- [glue30.dll](../tools/glue30-dll.md) (used by 1 threat actors)
- [msvcrt58.sqt](../tools/msvcrt58-sqt.md) (used by 1 threat actors)
- [updater.mod](../tools/updater-mod.md) (used by 1 threat actors)
- [zl4vq.sqt](../tools/zl4vq-sqt.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[dfrgntfs5.sqt](../tools/dfrgntfs5-sqt.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[glue30.dll](../tools/glue30-dll.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[msvcrt58.sqt](../tools/msvcrt58-sqt.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[updater.mod](../tools/updater-mod.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[zl4vq.sqt](../tools/zl4vq-sqt.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Defense
- civilian

## References
- https://securelist.com/darkuniverse-the-mysterious-apt-framework-27/94897/

## Graph Relationships
- USES -> tool: `dfrgntfs5-sqt`
- USES -> tool: `glue30-dll`
- USES -> tool: `msvcrt58-sqt`
- USES -> tool: `updater-mod`
- USES -> tool: `zl4vq-sqt`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `civilian`
- OPERATES_IN -> country: `unknown`

