# TA455, Smoke Sandstorm

## Aliases
- TA455
- Smoke Sandstorm
- Bohrium
- DEV-0056
- Yellow Dev 13
- UNC1549

## Description
A subgroup of {{Magic Hound, APT 35, Cobalt Illusion, Charming Kitten}}.

(Microsoft) Smoke Sandstorm (formerly BOHRIUM/DEV-0056) compromised email accounts at a Bahrain-based IT integration company in September 2021. This company works on IT integration with Bahrain Government clients, who were likely Smoke Sandstorm’s ultimate target. Smoke Sandstorm also compromised various accounts at a partially government-owned organization in the Middle East that provides information and communications technology to the defense and transportation sectors, which are targets of interest to the Iranian regime. In May of 2022, Microsoft took legal action to disrupt spear phishing operations linked to Smoke Sandstorm.

There seems to be overlap with {{Tortoiseshell, Imperial Kitten}}.

## Motivation
- Information theft and espionage

## Known Tools
- [LIGHTRAIL](../tools/lightrail.md) (used by 1 threat actors)
- [MINIBIKE](../tools/minibike.md) (used by 1 threat actors)
- [MINIBUS](../tools/minibus.md) (used by 1 threat actors)
- [SlugResin](../tools/slugresin.md) (used by 1 threat actors)
- [SnailResin](../tools/snailresin.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[LIGHTRAIL](../tools/lightrail.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MINIBIKE](../tools/minibike.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MINIBUS](../tools/minibus.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SlugResin](../tools/slugresin.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SnailResin](../tools/snailresin.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2022-06', 'activity': 'When Cats Fly: Suspected Iranian Threat Actor UNC1549 Targets Israeli and Middle East Aerospace and Defense Sectors\nhttps://www.mandiant.com/resources/blog/suspected-iranian-unc1549-targets-israel-middle-east'}
- {'date': '2023-09', 'activity': 'Operation “Iranian Dream Job”\nIranian “Dream Job” Campaign 11.24\nhttps://www.clearskysec.com/wp-content/uploads/2024/11/Iranian-Dream-Job-ver1.pdf'}

## Countries
- Iran

## Sectors
- Aerospace
- Aviation
- Defense

## References
- https://www.microsoft.com/en-us/security/security-insider/smoke-sandstorm

## Graph Relationships
- USES -> tool: `lightrail`
- USES -> tool: `minibike`
- USES -> tool: `minibus`
- USES -> tool: `slugresin`
- USES -> tool: `snailresin`
- RELATED_TO -> operation: `date-2022-06-activity-when-cats-fly-suspected-iranian-threat-actor-unc1549-targets-11d51d81124d`
- RELATED_TO -> operation: `date-2023-09-activity-operation-iranian-dream-job-niranian-dream-job-campaign-11-24-7ee63f8eee00`
- TARGETS -> sector: `aerospace`
- TARGETS -> sector: `aviation`
- TARGETS -> sector: `defense`
- OPERATES_IN -> country: `iran`

