# ITG18

## Aliases
- None

## Description
(IBM) IBM X-Force Incident Response Intelligence Services (IRIS) has uncovered rare details on the operations of the suspected Iranian threat group ITG18, which overlaps with {{Magic Hound, APT 35, Cobalt Illusion, Charming Kitten}}, {{Rocket Kitten, Newscaster, NewsBeef}} and {{APT 42}}. In the past few weeks, ITG18 has been associated with targeting of pharmaceutical companies and the U.S. presidential campaigns. Now, due to operational errors—a basic misconfiguration—by suspected ITG18 associates, a server with more than 40 gigabytes of data on their operations has been analyzed by X-Force IRIS analysts.

Rarely are there opportunities to understand how the operator behaves behind the keyboard, and even rarer still are there recordings the operator self-produced showing their operations. But that is exactly what X-Force IRIS uncovered on an ITG18 operator whose OPSEC failures provide a unique behind-the-scenes look into their methods, and potentially, their legwork for a broader operation that is likely underway.

## Motivation
- Information theft and espionage

## Known Tools
- None

## Threat Actor Interconnection Index
- None

## Related Groups
- None

## Operations
- {'date': '2020-05', 'activity': 'During a three-day period in May 2020, IBM X-Force IRIS discovered the 40 GBs of video and data files being uploaded to a server that hosted numerous ITG18 domains used in earlier 2020 activity. Some of the videos showed the operator managing adversary-created accounts while others showed the operator testing access and exfiltrating data from previously compromised accounts.\nhttps://securityintelligence.com/posts/new-research-exposes-iranian-threat-group-operations/'}

## Countries
- Iran

## Sectors
- Defense
- Government
- Pharmaceutical

## References
- https://securityintelligence.com/posts/new-research-exposes-iranian-threat-group-operations/
- https://securityintelligence.com/posts/itg18-operational-security-errors-plague-iranian-threat-group/

## Graph Relationships
- RELATED_TO -> operation: `date-2020-05-activity-during-a-three-day-period-in-may-2020-ibm-x-force-iris-discov-7b8923c59c75`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- TARGETS -> sector: `pharmaceutical`
- OPERATES_IN -> country: `iran`

