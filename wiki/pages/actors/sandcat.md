# SandCat

## Aliases
- None

## Description
(Kaspersky) SandCat is a relatively new APT group; we first observed them in 2018, although it would appear they have been around for some time,” Costin Raiu, director of global research and analysis team at Kaspersky Lab, told Threatpost. “They use both FinFisher/FinSpy [spyware] and the CHAINSHOT framework in attacks, coupled with various zero-days. Targets of SandCat have been mostly observed in Middle East, including but not limited to Saudi Arabia.

## Motivation
- Information theft and espionage

## Known Tools
- [FinFisher](../tools/finfisher.md) (used by 3 threat actors)
- [CHAINSHOT](../tools/chainshot.md) (used by 1 threat actors)
- [several-0-days](../tools/several-0-days.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[FinFisher](../tools/finfisher.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [BlackOasis](../actors/blackoasis.md)
  - [Dark Caracal](../actors/dark-caracal.md)
- **[CHAINSHOT](../tools/chainshot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[several-0-days](../tools/several-0-days.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Uzbekistan

## Sectors
- None

## References
- https://threatpost.com/sandcat-fruityarmor-exploiting-microsoft-win32k/142751/
- https://www.vice.com/en_us/article/3kx5y3/uzbekistan-hacking-operations-uncovered-due-to-spectacularly-bad-opsec

## Graph Relationships
- USES -> tool: `finfisher`
- USES -> tool: `chainshot`
- USES -> tool: `several-0-days`
- OPERATES_IN -> country: `uzbekistan`

