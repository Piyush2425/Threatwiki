# Sowbug

## Aliases
- G0054

## Description
(Symantec) Symantec has identified a previously unknown group called Sowbug that has been conducting highly targeted cyberattacks against organizations in South America and Southeast Asia and appears to be heavily focused on foreign policy institutions and diplomatic targets. Sowbug has been seen mounting classic espionage attacks by stealing documents from the organizations it infiltrates.

Symantec saw the first evidence of Sowbug-related activity with the discovery in March 2017 of an entirely new piece of malware called Felismus used against a target in Southeast Asia.  We have subsequently identified further victims on both sides of the Pacific Ocean. While the Felismus tool was first identified in March of this year, its association with Sowbug was unknown until now. Symantec has also been able to connect earlier attack campaigns with Sowbug, demonstrating that it has been active since at least early-2015 and may have been operating even earlier.

To date, Sowbug appears to be focused mainly on government entities in South America and Southeast Asia and has infiltrated organizations in Argentina, Brazil, Ecuador, Peru, Brunei and Malaysia. The group is well resourced, capable of infiltrating multiple targets simultaneously and will often operate outside the working hours of targeted organizations in order to maintain a low profile.

## Motivation
- Information theft and espionage

## Known Tools
- [Felismus](../tools/felismus.md) (used by 1 threat actors)
- [StarLoader](../tools/starloader.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Felismus](../tools/felismus.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[StarLoader](../tools/starloader.md)**: used by **1** threat actors.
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
- https://www.symantec.com/connect/blogs/sowbug-cyber-espionage-group-targets-south-american-and-southeast-asian-governments

## Graph Relationships
- USES -> tool: `felismus`
- USES -> tool: `starloader`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `unknown`

