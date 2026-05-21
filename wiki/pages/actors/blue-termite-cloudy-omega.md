# Blue Termite, Cloudy Omega

## Aliases
- Blue Termite
- Cloudy Omega

## Description
(Kaspersky) In October 2014, Kaspersky Lab started to research “Blue Termite”, an Advanced Persistent Threat (APT) targeting Japan. The oldest sample we’ve seen up to now is from November 2013.

This is not the first time the country has been a victim of an APT. However, the attack is different in two respects: unlike other APTs, the main focus of Blue Termite is to attack Japanese organizations; and most of their C2s are located in Japan. One of the top targets is the Japan Pension Service, but the list of targeted industries includes government and government agencies, local governments, public interest groups, universities, banks, financial services, energy, communication, heavy industry, chemical, automotive, electrical, news media, information services sector, health care, real estate, food, semiconductor, robotics, construction, insurance, transportation and so on. Unfortunately, the attack is still active and the number of victims has been increasing.

## Motivation
- Information theft and espionage

## Known Tools
- [Emdivi](../tools/emdivi.md) (used by 2 threat actors)
- [0-days-from-the-hacking-team-breach](../tools/0-days-from-the-hacking-team-breach.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Emdivi](../tools/emdivi.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
- **[0-days-from-the-hacking-team-breach](../tools/0-days-from-the-hacking-team-breach.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Automotive
- Chemical
- Construction
- Education
- Energy
- Financial
- Food and Agriculture
- Government
- Healthcare
- High-Tech
- Industrial
- IT
- Media
- Telecommunications
- Transportation
- Real estate and several others

## References
- https://securelist.com/new-activity-of-the-blue-termite-apt/71876/
- https://www.symantec.com/connect/blogs/operation-cloudyomega-ichitaro-zero-day-and-ongoing-cyberespionage-campaign-targeting-japan

## Graph Relationships
- USES -> tool: `emdivi`
- USES -> tool: `0-days-from-the-hacking-team-breach`
- TARGETS -> sector: `automotive`
- TARGETS -> sector: `chemical`
- TARGETS -> sector: `construction`
- TARGETS -> sector: `education`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `food-and-agriculture`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `high-tech`
- TARGETS -> sector: `industrial`
- TARGETS -> sector: `it`
- TARGETS -> sector: `media`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `transportation`
- TARGETS -> sector: `real-estate-and-several-others`
- OPERATES_IN -> country: `china`

