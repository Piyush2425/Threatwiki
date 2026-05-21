# Pat Bear, APT-C-37

## Aliases
- Pat Bear
- APT-C-37
- Racquet Bear

## Description
A subgroup of {{Syrian Electronic Army (SEA), Deadeye Jackal}}.

(Qihoo 360) Since October 2015, the Pat Bear Organization (APT-C-37) has launched a well-organized, targeted and persistent attack against the “Islamic State”. Watering hole was used to delivery sample in this attack. The malicious samples were mainly disguised as chat software and some common software in specific fields. This Trojan has many functions such as stealing messages, contacts, WhatsApp and Telegram data, and uploading files using FTP. After reversing and correlation, we found that there is a strong correlation between the Pat Bear Organization and the Golden Rat issue, so this attack activity belongs to another branch of the Syrian Electronic Army.

## Motivation
- Information theft and espionage

## Known Tools
- [njRAT](../tools/njrat.md) (used by 22 threat actors)
- [H-Worm](../tools/h-worm.md) (used by 4 threat actors)
- [SpyNote RAT](../tools/spynote-rat.md) (used by 4 threat actors)
- [DroidJack](../tools/droidjack.md) (used by 2 threat actors)
- [SSLove RAT](../tools/sslove-rat.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[njRAT](../tools/njrat.md)**: used by **22** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Goldmouse, APT-C-27](../actors/goldmouse-apt-c-27.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Group5](../actors/group5.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - +13 more groups
- **[H-Worm](../tools/h-worm.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Molerats, Extreme Jackal, Gaza Cybergang](../actors/molerats-extreme-jackal-gaza-cybergang.md)
  - [TA2541](../actors/ta2541.md)
  - [WIRTE Group](../actors/wirte-group.md)
- **[SpyNote RAT](../tools/spynote-rat.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [OilAlpha](../actors/oilalpha.md)
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
  - [Syrian Electronic Army (SEA), Deadeye Jackal](../actors/syrian-electronic-army-sea-deadeye-jackal.md)
- **[DroidJack](../tools/droidjack.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Group5](../actors/group5.md)
- **[SSLove RAT](../tools/sslove-rat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Syria

## Sectors
- Defense

## References
- http://blogs.360.cn/post/SEA_role_influence_cyberattacks.html
- https://cybersecurity.att.com/blogs/labs-research/alien-labs-2019-analysis-of-threat-groups-molerats-and-apt-c-37#When:14:00:00Z

## Graph Relationships
- USES -> tool: `droidjack`
- USES -> tool: `h-worm`
- USES -> tool: `njrat`
- USES -> tool: `spynote-rat`
- USES -> tool: `sslove-rat`
- TARGETS -> sector: `defense`
- OPERATES_IN -> country: `syria`

