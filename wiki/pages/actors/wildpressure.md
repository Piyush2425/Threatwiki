# WildPressure

## Aliases
- WilePressure

## Description
(Kaspersky) In August 2019, Kaspersky discovered a malicious campaign distributing a fully fledged C++ Trojan that we call Milum. All the victims we registered were organizations from the Middle East. At least some of them are related to industrial sector. Our Kaspersky Threat Attribution Engine (KTAE) doesn’t show any code similarities with known campaigns. Nor have we seen any target intersections. In fact, we found just three almost unique samples, all in one country. So we consider the attacks to be targeted and have currently named this operation WildPressure.

## Motivation
- Information theft and espionage

## Known Tools
- [Milum](../tools/milum.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Milum](../tools/milum.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2021 Spring', 'activity': 'WildPressure targets the macOS platform\nhttps://securelist.com/wildpressure-targets-macos/103072/'}

## Countries
- [Unknown]

## Sectors
- Industrial
- Oil and gas

## References
- https://securelist.com/wildpressure-targets-industrial-in-the-middle-east/96360/

## Graph Relationships
- USES -> tool: `milum`
- RELATED_TO -> operation: `date-2021-spring-activity-wildpressure-targets-the-macos-platform-nhttps-securelist-650cd63cad38`
- TARGETS -> sector: `industrial`
- TARGETS -> sector: `oil-and-gas`
- OPERATES_IN -> country: `unknown`

