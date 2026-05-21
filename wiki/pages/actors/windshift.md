# WindShift

## Aliases
- Windy Phoenix
- G0112

## Description
(Palo Alto) In August of 2018, DarkMatter released a report entitled “In the Trails of WindShift APT”, which unveiled a threat actor with TTPs very similar to those of {{Bahamut}}. Subsequently, two additional articles were released by Objective-See which provide an analysis of some validated WindShift samples targeting OSX systems. Pivoting on specific file attributes and infrastructure indicators, Unit 42 was able to identify and correlate additional attacker activity and can now provide specific details on a targeted WindShift attack as it unfolded at a Middle Eastern government agency.

## Motivation
- Information theft and espionage

## Known Tools
- [WindTail](../tools/windtail.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[WindTail](../tools/windtail.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Government

## References
- https://unit42.paloaltonetworks.com/shifting-in-the-wind-windshift-attacks-target-middle-eastern-governments/
- https://gsec.hitb.org/materials/sg2018/D1%20COMMSEC%20-%20In%20the%20Trails%20of%20WINDSHIFT%20APT%20-%20Taha%20Karim.pdf

## Graph Relationships
- USES -> tool: `windtail`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `unknown`

