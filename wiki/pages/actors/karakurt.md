# Karakurt

## Aliases
- Mushy Scorpius

## Description
(Accenture) Accenture Security has identified a new threat group, the self-proclaimed Karakurt Hacking Team, that has impacted over 40 victims across multiple geographies. The threat group is financially motivated, opportunistic in nature, and so far, appears to target smaller companies or corporate subsidiaries versus the alternative big game hunting approach. Based on intrusion analysis to date, the threat group focuses solely on data exfiltration and subsequent extortion, rather than the more destructive ransomware deployment. In addition, Accenture Security assesses with moderate-to-high confidence that the threat group’s extortion approach includes steps to avoid, as much as possible, drawing attention to its activities.

## Motivation
- Financial gain

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [7-Zip](../tools/7-zip.md) (used by 7 threat actors)
- [AnyDesk](../tools/anydesk.md) (used by 2 threat actors)
- [FileZilla](../tools/filezilla.md) (used by 1 threat actors)
- [WinZip](../tools/winzip.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Cobalt Strike](../tools/cobalt-strike.md)**: used by **67** threat actors.
  Other groups using this tool:
  - [ALTDOS, Desorden](../actors/altdos-desorden.md)
  - [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Barium](../actors/barium.md)
  - [Bronze Highland](../actors/bronze-highland.md)
  - +58 more groups
- **[Mimikatz](../tools/mimikatz.md)**: used by **62** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Boss Spider, Gold Lowell](../actors/boss-spider-gold-lowell.md)
  - +53 more groups
- **[Living off the Land](../tools/living-off-the-land.md)**: used by **58** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [BlackTech, Circuit Panda, Radio Panda](../actors/blacktech-circuit-panda-radio-panda.md)
  - +49 more groups
- **[7-Zip](../tools/7-zip.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [ChamelGang](../actors/chamelgang.md)
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
  - [TA2101, Maze Team](../actors/ta2101-maze-team.md)
  - [Traveling Spider](../actors/traveling-spider.md)
  - [UNC2447](../actors/unc2447.md)
- **[AnyDesk](../tools/anydesk.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Scattered Spider](../actors/scattered-spider.md)
- **[FileZilla](../tools/filezilla.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[WinZip](../tools/winzip.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2022-09', 'activity': 'Migration policy org confirms cyberattack after extortion group touts theft\nhttps://therecord.media/migration-policy-org-confirms-cyberattack-after-extortion-group-touts-theft/'}

## Countries
- [Unknown]

## Sectors
- Energy
- Entertainment
- Healthcare
- Hospitality
- Industrial
- Manufacturing
- Retail
- Technology

## References
- https://www.accenture.com/us-en/blogs/cyber-defense/karakurt-threat-mitigation
- https://www.cisa.gov/uscert/ncas/alerts/aa22-152a
- https://blog.malwarebytes.com/cybercrime/2022/06/karakurt-extortion-group-threat-profile/

## Graph Relationships
- USES -> tool: `7-zip`
- USES -> tool: `anydesk`
- USES -> tool: `cobalt-strike`
- USES -> tool: `filezilla`
- USES -> tool: `mimikatz`
- USES -> tool: `winzip`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2022-09-activity-migration-policy-org-confirms-cyberattack-after-extortion-gro-d78af339829d`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `entertainment`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `hospitality`
- TARGETS -> sector: `industrial`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `retail`
- TARGETS -> sector: `technology`
- OPERATES_IN -> country: `unknown`

