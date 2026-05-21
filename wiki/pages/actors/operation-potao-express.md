# Operation Potao Express

## Aliases
- None

## Description
(ESET) We presented our initial findings based on research into the Win32/Potao malware family in June, in our CCCC 2015 presentation in Copenhagen. Today, we are releasing the full whitepaper on the Potao malware with additional findings, the cyberespionage campaigns where it was employed, and its connection to a backdoor in the form of a modified version of the TrueCrypt encryption software.

Like BlackEnergy, the malware used by the so-called {{Sandworm Team, Iron Viking, Voodoo Bear}} APT group (also known as Quedagh), Potao is an example of targeted espionage malware directed mostly at targets in Ukraine and a number of other post-Soviet countries, including Russia, Georgia and Belarus.

## Motivation
- Information theft and espionage

## Known Tools
- [FakeTC](../tools/faketc.md) (used by 2 threat actors)
- [Patao](../tools/patao.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[FakeTC](../tools/faketc.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TeleBots](../actors/telebots.md)
- **[Patao](../tools/patao.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- None

## References
- https://www.welivesecurity.com/wp-content/uploads/2015/07/Operation-Potao-Express_final_v2.pdf

## Graph Relationships
- USES -> tool: `faketc`
- USES -> tool: `patao`
- OPERATES_IN -> country: `unknown`

