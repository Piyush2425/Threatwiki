# Syrian Electronic Army (SEA), Deadeye Jackal

## Aliases
- Syrian Electronic Army
- Syria Malware Team
- Deadeye Jackal
- ATK 196
- TAG-CT2

## Description
(Qihoo 360) In April 2011, only days after anti-regime protests escalated in Syria, Syrian Electronic Army (SEA) emerged on Facebook to support the government’s Syrian President Bashar al-Assad. In May 5, 2011 the Syrian Computer Society registered SEA’s website (syrian-es.com). Because Syria's domain registration authority registered the hacker site, some security experts have written that the group was supervised by the Syrian state. SEA claimed on its webpage to be no official entity, but 'a group of enthusiastic Syrian youths who could not stay passive towards the massive distortion of facts about the recent uprising in Syria'. As soon as May 27, 2011 SEA had removed text that denied it was an official entity. On the new page, the description of 'not an official entity' was removed, only says that it was established by a group of young Syrian enthusiasts to combat the use of the Internet, especially people that use of Facebook in Syria to 'spread hatred' and 'destroy peace'.

The Syrian Electronic Army uses spam, website defacement, malware, phishing and denial of service attacks against political opposition groups, Western news agencies, human rights groups and seemingly neutral websites for Syrian conflicts. It also attacked government websites in the Middle East and Europe as well as US defense contractors. The Syrian Electronic Army is the first Arab organization to set up a public Internet army on its national network to openly launch cyber-attacks on its enemies.

Syrian Electronic Army has 2 subgroups:
1. {{Subgroup: Goldmouse, APT-C-27}}
2. {{Subgroup: Pat Bear, APT-C-37}}

## Motivation
- Information theft and espionage

## Known Tools
- [SpyNote RAT](../tools/spynote-rat.md) (used by 4 threat actors)
- [AndoServer](../tools/andoserver.md) (used by 1 threat actors)
- [SandroRAT](../tools/sandrorat.md) (used by 1 threat actors)
- [SilverHawk](../tools/silverhawk.md) (used by 1 threat actors)
- [SLRat](../tools/slrat.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[SpyNote RAT](../tools/spynote-rat.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [OilAlpha](../actors/oilalpha.md)
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
  - [Pat Bear, APT-C-37](../actors/pat-bear-apt-c-37.md)
- **[AndoServer](../tools/andoserver.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SandroRAT](../tools/sandrorat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SilverHawk](../tools/silverhawk.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SLRat](../tools/slrat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2016 Mid', 'activity': "In recent years, the group has seemingly kept a low profile, but the SEA hasn't ceased activity: it's altered tactics and is now delivering custom Android malware to opponents of the Assad regime for the purposes of surveillance.\nhttps://www.zdnet.com/article/these-hackers-are-using-android-surveillance-malware-to-target-opponents-of-the-syrian-government/"}
- {'date': '2018-01', 'activity': 'Lookout researchers have uncovered a long-running surveillance campaign tied to Syrian nation-state actors, which recently started using the novel coronavirus as its newest lure to entice its targets to download malware.\nhttps://blog.lookout.com/nation-state-mobile-malware-targets-syrians-with-covid-19-lures'}

## Countries
- Syria

## Sectors
- Defense
- Government
- High-Tech
- Media
- Retail
- Telecommunications
- dissidents

## References
- http://blogs.360.cn/post/SEA_role_influence_cyberattacks.html
- https://en.wikipedia.org/wiki/Syrian_Electronic_Army

## Graph Relationships
- USES -> tool: `andoserver`
- USES -> tool: `sandrorat`
- USES -> tool: `silverhawk`
- USES -> tool: `slrat`
- USES -> tool: `spynote-rat`
- RELATED_TO -> operation: `date-2016-mid-activity-in-recent-years-the-group-has-seemingly-kept-a-low-profile-b-42e3ffe80ce7`
- RELATED_TO -> operation: `date-2018-01-activity-lookout-researchers-have-uncovered-a-long-running-surveillanc-119cb9f3099e`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- TARGETS -> sector: `high-tech`
- TARGETS -> sector: `media`
- TARGETS -> sector: `retail`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `dissidents`
- OPERATES_IN -> country: `syria`

