# APT 4, Maverick Panda, Wisp Team

## Aliases
- APT 4
- Maverick Panda
- Wisp Team
- Sykipot
- TG-0623
- Bronze Edison
- Sodium
- Salmon Typhoo

## Description
(Trend Micro) Sykipot has a history of primarily targeting US Defense Initial Base (DIB) and key industries such as telecommunications, computer hardware, government contractors, and aerospace. Open source review of 15 major Sykipot attacks over the last 6 years confirm this.

Recently, we encountered a case where Sykipot variants were gathering information related to the civil aviation sector.  The exploitation occurred at a target consistent with their history, the information sought raises new interest. The intentions of this latest round of targeting are unclear, but it represents a change in shift in objectives or mission.

## Motivation
- Information theft and espionage

## Known Tools
- [XMRig](../tools/xmrig.md) (used by 3 threat actors)
- [Sykipot](../tools/sykipot.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[XMRig](../tools/xmrig.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Pacha Group](../actors/pacha-group.md)
- **[Sykipot](../tools/sykipot.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Samurai Panda](../actors/samurai-panda.md)

## Related Groups
- None

## Operations
- {'date': '2011-12', 'activity': 'Are the Sykipot’s authors obsessed with next generation US drones?\nhttps://cybersecurity.att.com/blogs/labs-research/are-the-sykipots-authors-obsessed-with-next-generation-us-drones'}
- {'date': '2012-01', 'activity': 'Sykipot variant hijacks DOD and Windows smart cards\nhttps://cybersecurity.att.com/blogs/labs-research/sykipot-variant-hijacks-dod-and-windows-smart-cards'}
- {'date': '2012-07', 'activity': 'Sykipot is back\nhttps://cybersecurity.att.com/blogs/labs-research/sykipot-is-back'}
- {'date': '2013-03', 'activity': 'New Sykipot developments\nhttps://cybersecurity.att.com/blogs/labs-research/new-sykipot-developments'}
- {'date': '2013-09', 'activity': 'Sykipot Now Targeting US Civil Aviation Sector Information\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/sykipot-now-targeting-us-civil-aviation-sector-information/'}
- {'date': '2015', 'activity': 'A group dubbed APT4 is suspected to be behind a breach of an Asian airline company discovered in the second quarter of this year. Its attack style uses well-written and researched ‘spear-phishes’ with industry themes. The attacks were aimed at public key infrastructure targets.\nhttps://www.digitalnewsasia.com/digital-economy/asia-in-the-crosshairs-of-apt-attackers-fireeye-cto'}
- {'date': '2018-10', 'activity': 'The report also mentions some attacks conducted by APT4 which includes sending malicious emails to a blockchain gaming start-up last year and attacking a cryptocurrency exchange in June 2018. In last October, the group also used XMRig, a Monero cryptocurrency mining tool in the target’s computer.\nhttps://mycryptomag.com/2019/08/08/cryptocurrency-firms-are-targets-of-state-sponsored-hacking-group-from-china/'}

## Countries
- China

## Sectors
- Aerospace
- Aviation
- Defense
- Government
- Telecommunications

## References
- https://blog.trendmicro.com/trendlabs-security-intelligence/sykipot-now-targeting-us-civil-aviation-sector-information/
- https://www.microsoft.com/en-us/security/blog/2024/02/14/staying-ahead-of-threat-actors-in-the-age-of-ai/

## Graph Relationships
- USES -> tool: `sykipot`
- USES -> tool: `xmrig`
- RELATED_TO -> operation: `date-2011-12-activity-are-the-sykipot-s-authors-obsessed-with-next-generation-us-dr-6daea92fed5a`
- RELATED_TO -> operation: `date-2012-01-activity-sykipot-variant-hijacks-dod-and-windows-smart-cards-nhttps-cy-09f591211d59`
- RELATED_TO -> operation: `date-2012-07-activity-sykipot-is-back-nhttps-cybersecurity-att-com-blogs-labs-resea-b4be8c7aac43`
- RELATED_TO -> operation: `date-2013-03-activity-new-sykipot-developments-nhttps-cybersecurity-att-com-blogs-l-d87d4c414f6f`
- RELATED_TO -> operation: `date-2013-09-activity-sykipot-now-targeting-us-civil-aviation-sector-information-nh-a80e4833cb4c`
- RELATED_TO -> operation: `date-2015-activity-a-group-dubbed-apt4-is-suspected-to-be-behind-a-breach-of-an-asi-28369b944a50`
- RELATED_TO -> operation: `date-2018-10-activity-the-report-also-mentions-some-attacks-conducted-by-apt4-which-75ef3d6bd179`
- TARGETS -> sector: `aerospace`
- TARGETS -> sector: `aviation`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `china`

