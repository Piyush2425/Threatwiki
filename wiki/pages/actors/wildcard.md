# WildCard

## Aliases
- None

## Description
(Intezer) Our research team has identified a new APT group, dubbed “WildCard,” initially detected through its use of the SysJoker malware, which targeted Israel’s educational sector in 2021. WildCard has since expanded its reach, creating sophisticated malware variants disguised as legitimate software, and a recently developed malware called ‘RustDown,’ written in Rust for potential operational advantages. Connections to {{Operation Electric Powder}} indicate WildCard’s advanced capabilities with a focus on critical sectors within Israel. While we’ve begun to understand WildCard’s tactics and methods, their precise identity is still enigmatic, demanding deeper analysis and collaboration within the infosec community.

## Motivation
- Information theft and espionage

## Known Tools
- [SysJoker](../tools/sysjoker.md) (used by 2 threat actors)
- [RustDown](../tools/rustdown.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[SysJoker](../tools/sysjoker.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Operation Electric Powder](../actors/operation-electric-powder.md)
- **[RustDown](../tools/rustdown.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Education
- Industrial

## References
- https://intezer.com/blog/research/wildcard-evolution-of-sysjoker-cyber-threat/
- https://research.checkpoint.com/2023/israel-hamas-war-spotlight-shaking-the-rust-off-sysjoker/

## Graph Relationships
- USES -> tool: `rustdown`
- USES -> tool: `sysjoker`
- TARGETS -> sector: `education`
- TARGETS -> sector: `industrial`
- OPERATES_IN -> country: `unknown`

