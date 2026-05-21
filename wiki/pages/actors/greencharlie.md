# GreenCharlie

## Aliases
- None

## Description
(Recorded Future) In August 2024, open sources revealed that US political campaign officials and affiliates were targeted as part of Mint Sandstorm and {{APT 42}} operations. In this report, we discuss threat activity associated with the Iran-nexus group we track as GreenCharlie, which overlaps with {{Magic Hound, APT 35, Cobalt Illusion, Charming Kitten}}. Recorded Future has tracked Iran-linked GreenCharlie activity and malicious infrastructure since 2020. Our global Network Intelligence capability has allowed us to identify and track a large and rapidly evolving cluster of infrastructure used to support GreenCharlie cyber-espionage campaigns. Now, we have been able to link this network to the recent targeting of US political campaigns.

## Motivation
- Information theft and espionage

## Known Tools
- [GORBLE](../tools/gorble.md) (used by 2 threat actors)
- [NOKNOK](../tools/noknok.md) (used by 2 threat actors)
- [POWERSTAR](../tools/powerstar.md) (used by 2 threat actors)
- [TAMECAT](../tools/tamecat.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[GORBLE](../tools/gorble.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [APT 42](../actors/apt-42.md)
- **[NOKNOK](../tools/noknok.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
- **[POWERSTAR](../tools/powerstar.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
- **[TAMECAT](../tools/tamecat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [APT 42](../actors/apt-42.md)

## Related Groups
- None

## Operations
- None

## Countries
- Iran

## Sectors
- None

## References
- https://go.recordedfuture.com/hubfs/reports/cta-ir-2024-0820.pdf

## Graph Relationships
- USES -> tool: `gorble`
- USES -> tool: `noknok`
- USES -> tool: `powerstar`
- USES -> tool: `tamecat`
- OPERATES_IN -> country: `iran`

