# Flying Kitten, Ajax Security Team

## Aliases
- Flying Kitten
- Ajax Security Team
- Group 26
- G0130

## Description
(FireEye) Members of this group have accounts on popular Iranian hacker forums such as ashiyane[.]org and shabgard[.]org, and they have engaged in website defacements under the group name “AjaxTM” since 2010. By 2014, the Ajax Security Team had transitioned from performing defacements (their last defacement was in December 2013) to malware-based espionage, using a methodology consistent with other advanced persistent threat actors in this region.

(Crowdstrike) CrowdStrike Intelligence has also been tracking and reporting internally on this threat group since mid-January 2014 under the name FLYING KITTEN, and since that time has seen targeting of multiple U.S.-based defense contractors as well as political dissidents.

## Motivation
- Information theft and espionage

## Known Tools
- [Stealer](../tools/stealer.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Stealer](../tools/stealer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2013', 'activity': 'Operation “Saffron Rose”\nhttps://www.fireeye.com/content/dam/fireeye-www/global/en/current-threats/pdfs/rpt-operation-saffron-rose.pdf'}

## Countries
- Iran

## Sectors
- Defense
- dissidents

## References
- https://www.crowdstrike.com/blog/cat-scratch-fever-crowdstrike-tracks-newly-reported-iranian-actor-flying-kitten/

## Graph Relationships
- USES -> tool: `stealer`
- RELATED_TO -> operation: `date-2013-activity-operation-saffron-rose-nhttps-www-fireeye-com-content-dam-fireey-4b7c23b051d8`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `dissidents`
- OPERATES_IN -> country: `iran`

