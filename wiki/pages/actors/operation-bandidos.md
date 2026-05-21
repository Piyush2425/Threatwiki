# Operation Bandidos

## Aliases
- None

## Description
(ESET) In 2021 we detected an ongoing campaign targeting corporate networks in Spanish-speaking countries, with 90% of the detections in Venezuela. When comparing the malware used in this campaign with what was previously documented, we found new functionality and changes to this malware, known as Bandook. We also found that this campaign targeting Venezuela, despite being active since at least 2015, has somehow remained undocumented. Given the malware used and the targeted locale, we chose to name this campaign Bandidos.

## Motivation
- Information theft and espionage

## Known Tools
- [Bandook](../tools/bandook.md) (used by 3 threat actors)

## Threat Actor Interconnection Index
- **[Bandook](../tools/bandook.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Dark Caracal](../actors/dark-caracal.md)
  - [Operation Manul](../actors/operation-manul.md)

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- None

## References
- https://www.welivesecurity.com/2021/07/07/bandidos-at-large-spying-campaign-latin-america/

## Graph Relationships
- USES -> tool: `bandook`
- OPERATES_IN -> country: `unknown`

