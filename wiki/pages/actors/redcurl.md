# RedCurl

## Aliases
- Red Wolf
- Earth Kapre

## Description
(ZDNet) Security researchers have uncovered a new Russian-speaking hacking group that they claim has been focusing on the past three years on corporate espionage, targeting companies across the world to steal documents that contain commercial secrets and employee personal data.

Named RedCurl, the activities of this new group have been detailed in a 57-page report released today by cyber-security firm Group-IB.

The company has been tracking the group since the summer of 2019 when it was first called to investigate a security breach at a company hacked by the group.

Since then, Group-IB said it identified 26 other RedCurl attacks, carried out against 14 organizations, going as far back as 2018.

## Motivation
- Information theft and espionage

## Known Tools
- [Impacket](../tools/impacket.md) (used by 17 threat actors)
- [LaZagne](../tools/lazagne.md) (used by 15 threat actors)

## Threat Actor Interconnection Index
- **[Impacket](../tools/impacket.md)**: used by **17** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [Cadet Blizzard](../actors/cadet-blizzard.md)
  - [DEV-0270, Nemesis Kitten](../actors/dev-0270-nemesis-kitten.md)
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
  - [LightBasin](../actors/lightbasin.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Operation Ghostwriter](../actors/operation-ghostwriter.md)
  - +8 more groups
- **[LaZagne](../tools/lazagne.md)**: used by **15** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Evilnum](../actors/evilnum.md)
  - [Gallium](../actors/gallium.md)
  - [Gangnam Industrial Style](../actors/gangnam-industrial-style.md)
  - [IAmTheKing](../actors/iamtheking.md)
  - [Leafminer, Raspite](../actors/leafminer-raspite.md)
  - +6 more groups

## Related Groups
- None

## Operations
- {'date': '2021', 'activity': 'RedCurl: The awakening\nhttps://www.group-ib.com/resources/threat-research/red-curl-2.html'}
- {'date': '2022-11', 'activity': "RedCurl hackers return to spy on 'major Russian bank,' Australian company\nhttps://therecord.media/redcurl-hackers-russian-bank-australian-company"}
- {'date': '2023', 'activity': 'Hunting the hunter: BI.ZONE traces the footsteps of Red Wolf\nhttps://bi-zone.medium.com/hunting-the-hunter-bi-zone-traces-the-footsteps-of-red-wolf-3677783e164d'}
- {'date': '2023', 'activity': 'Unveiling Earth Kapre aka RedCurl’s Cyberespionage Tactics With Trend Micro MDR, Threat Intelligence\nhttps://www.trendmicro.com/en_us/research/24/c/unveiling-earth-kapre-aka-redcurls-cyberespionage-tactics-with-t.html'}
- {'date': '2025-03', 'activity': "RedCurl's Ransomware Debut: A Technical Deep Dive\nhttps://www.bitdefender.com/en-us/blog/businessinsights/redcurl-qwcrypt-ransomware-technical-deep-dive"}

## Countries
- [Unknown]

## Sectors
- Construction
- Financial
- Retail
- travel agencies and law and consulting firms

## References
- https://www.zdnet.com/article/redcurl-cybercrime-group-has-hacked-companies-for-three-years/
- https://www.group-ib.com/resources/threat-research/red-curl.html
- https://www.esentire.com/blog/unraveling-the-many-stages-and-techniques-used-by-redcurl-earthkapre-apt

## Graph Relationships
- USES -> tool: `impacket`
- USES -> tool: `lazagne`
- RELATED_TO -> operation: `date-2021-activity-redcurl-the-awakening-nhttps-www-group-ib-com-resources-threat-r-cbc1c86b5bc3`
- RELATED_TO -> operation: `date-2022-11-activity-redcurl-hackers-return-to-spy-on-major-russian-bank-australia-0ac9f85f0ccd`
- RELATED_TO -> operation: `date-2023-activity-hunting-the-hunter-bi-zone-traces-the-footsteps-of-red-wolf-nhtt-4cb76949a165`
- RELATED_TO -> operation: `date-2023-activity-unveiling-earth-kapre-aka-redcurl-s-cyberespionage-tactics-with-7d1c53792f4b`
- RELATED_TO -> operation: `date-2025-03-activity-redcurl-s-ransomware-debut-a-technical-deep-dive-nhttps-www-b-5bd739f61014`
- TARGETS -> sector: `construction`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `retail`
- TARGETS -> sector: `travel-agencies-and-law-and-consulting-firms`
- OPERATES_IN -> country: `unknown`

