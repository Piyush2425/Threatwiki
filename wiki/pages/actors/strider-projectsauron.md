# Strider, ProjectSauron

## Aliases
- Strider
- ProjectSauron
- G0041

## Description
(Symantec) Strider has been active since at least October 2011. The group has maintained a low profile until now and its targets have been mainly organizations and individuals that would be of interest to a nation state’s intelligence services. Symantec obtained a sample of the group’s Remsec malware from a customer who submitted it following its detection by our behavioral engine.

Remsec is primarily designed to spy on targets. It opens a back door on an infected computer, can log keystrokes, and steal files.

Strider has been highly selective in its choice of targets and, to date, Symantec has found evidence of infections in 36 computers across seven separate organizations. The group’s targets include a number of organizations and individuals located in Russia, an airline in China, an organization in Sweden, and an embassy in Belgium.

## Motivation
- Information theft and espionage

## Known Tools
- [Remsec](../tools/remsec.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Remsec](../tools/remsec.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- USA

## Sectors
- Defense
- Embassies
- Financial
- Government
- Telecommunications
- Scientific research centers

## References
- https://www.symantec.com/connect/blogs/strider-cyberespionage-group-turns-eye-sauron-targets
- https://media.kasperskycontenthub.com/wp-content/uploads/sites/43/2018/03/07190154/The-ProjectSauron-APT_research_KL.pdf

## Graph Relationships
- USES -> tool: `remsec`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `embassies`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `scientific-research-centers`
- OPERATES_IN -> country: `usa`

