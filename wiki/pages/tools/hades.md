# Hades

## Aliases
- None

## Description
(Accenture) At this time, it is unclear if the unknown threat group operates under an affiliate model, or if Hades is distributed by a single group. Under an affiliate model, developers’ partner with affiliates who are responsible for various tasks or stages of the operation lifecycle, such as distributing the malware, providing initial access to organizations or even target selection and reconnaissance. However, based on intrusion data from incident response engagements, the operators tailor their tactics and tooling to carefully selected targets and run a more “hands on keyboard” operation to inflict maximum damage and higher payouts.

In addition, we identified similarities in the Hades ransom notes to those that have been used by REvil ransomware operators, where portions of the ransom notes observed contain identical wording. The differentiating factors in the ransom notes are the operators’ contact information and the formatting of the ransom notes. While the ransom notes are similar, we do not have any evidence to suggest the threat groups or operations have any overlap at this time.

## Motivation
- Unknown

## Known Tools
- None


## Related Groups
- None

## Operations
- None

## Countries
- Unknown

## Sectors
- None

## References
- https://www.accenture.com/us-en/blogs/cyber-defense/unknown-threat-group-using-hades-ransomware
- https://awakesecurity.com/blog/incident-response-hades-ransomware-gang-or-hafnium/
- https://www.secureworks.com/blog/hades-ransomware-operators-use-distinctive-tactics-and-infrastructure
- https://www.accenture.com/us-en/blogs/security/ransomware-hades

## Graph Relationships
- USES -> tool: `brave-prince`
- USES -> tool: `gold-dragon`
- USES -> tool: `olympic-destroyer`
- USES -> tool: `runningrat`
- RELATED_TO -> operation: `date-2019-06-activity-hades-the-actor-behind-olympic-destroyer-is-still-alive-nhttp-a11f3853143c`
- RELATED_TO -> operation: `date-2020-02-activity-operation-trickymouse-nattacks-pretend-to-be-from-the-center-dcdf40a445c7`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- OPERATES_IN -> country: `russia`

## Used By Threat Actors (1)
- [Indrik Spider](../actors/indrik-spider.md)
