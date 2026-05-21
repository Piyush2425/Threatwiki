# Lancefly

## Aliases
- None

## Description
(Symantec) The Lancefly advanced persistent threat (APT) group is using a custom-written backdoor in attacks targeting organizations in South and Southeast Asia, in activity that has been ongoing for several years.

Lancefly may have some links to previously known groups, but these are low confidence, which led researchers at Symantec, by Broadcom Software, to classify this activity under a new group name.

Lancefly’s custom malware, which we have dubbed Merdoor, is a powerful backdoor that appears to have existed since 2018. Symantec researchers observed it being used in some activity in 2020 and 2021, as well as this more recent campaign, which continued into the first quarter of 2023. The motivation behind both these campaigns is believed to be intelligence gathering.

## Motivation
- Information theft and espionage

## Known Tools
- [Merdoor](../tools/merdoor.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Merdoor](../tools/merdoor.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Aviation
- Education
- Government
- Telecommunications

## References
- https://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/lancefly-merdoor-zxshell-custom-backdoor

## Graph Relationships
- USES -> tool: `merdoor`
- TARGETS -> sector: `aviation`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `unknown`

