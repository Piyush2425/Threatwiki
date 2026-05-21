# Cadelle

## Aliases
- None

## Description
(Symantec) Symantec telemetry identified Cadelle and {{Chafer, APT 39}} activity dating from as far back as July 2014, however, it’s likely that activity began well before this date. Command-and-control (C&C) registrant information points to activity possibly as early as 2011, while executable compilation times suggest early 2012. Their attacks continue to the present day. Symantec estimates that each team is made up of between 5 and 10 people.

There is evidence to suggest that the two teams may be connected in some way, though we cannot confirm this. A number of computers experienced both Cadelspy and Remexi infections within a small time window. In one instance, a computer was compromised with Backdoor.Cadelspy just minutes after being infected with Backdoor.Remexi. The Cadelle and Chafer groups also keep the same working hours and focus on similar targets. However, no sharing of C&C infrastructure between the teams has been observed.

If Cadelle and Chafer are not directly linked, then they may be separately working for a single entity. Their victim profile may be of interest to a nation state.

## Motivation
- Information theft and espionage

## Known Tools
- [Antak](../tools/antak.md) (used by 4 threat actors)
- [Cadelspy](../tools/cadelspy.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Antak](../tools/antak.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Carbanak, Anunak](../actors/carbanak-anunak.md)
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
- **[Cadelspy](../tools/cadelspy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Iran

## Sectors
- None

## References
- https://www.symantec.com/connect/blogs/iran-based-attackers-use-back-door-threats-spy-middle-eastern-targets

## Graph Relationships
- USES -> tool: `antak`
- USES -> tool: `cadelspy`
- OPERATES_IN -> country: `iran`

