# PittyTiger, Pitty Panda

## Aliases
- PittyTiger
- Pitty Panda
- G0011

## Description
(Airbus) Pitty Tiger is a group of attackers that have been active since at least 2011. They have targeted private companies in several sectors, such as defense and telecommunications, but also at least one government.

We have been able to track down this group of attackers and can provide detailed information about them. We were able to collect and reveal their “malware arsenal”. We also analyzed their technical organization.

Our investigations indicate that Pitty Tiger has not used any 0day vulnerability so far, rather they prefer using custom malware, developed for the group’s exclusive usage. Our discoveries indicate that Pitty Tiger is a group of attackers with the ability to stay under the radar, yet still not as mature as other groups of attackers we monitor.

Pitty Tiger is probably not a state-sponsored group of attackers. They lack the experience and financial support that one would expect from state-sponsored attackers. We suppose this group is opportunistic and sells its services to probable competitors of their targets in the private sector.

We have been able to leverage several attackers profiles, showing that the Pitty Tiger group is fairly small compared to other APT groups, which is probably why we saw them work on a very limited amount of targets.

There is some overlap with {{APT 5, Keyhole Panda}}.

## Motivation
- Information theft and espionage

## Known Tools
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [Gh0st RAT](../tools/gh0st-rat.md) (used by 25 threat actors)
- [Poison Ivy](../tools/poison-ivy.md) (used by 25 threat actors)
- [gsecdump](../tools/gsecdump.md) (used by 7 threat actors)
- [Enfal](../tools/enfal.md) (used by 2 threat actors)
- [Leo RAT](../tools/leo-rat.md) (used by 1 threat actors)
- [Paladin RAT](../tools/paladin-rat.md) (used by 1 threat actors)
- [pgift](../tools/pgift.md) (used by 1 threat actors)
- [Pitty](../tools/pitty.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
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
- **[Gh0st RAT](../tools/gh0st-rat.md)**: used by **25** threat actors.
  Other groups using this tool:
  - [Anchor Panda, APT 14](../actors/anchor-panda-apt-14.md)
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 18, Dynamite Panda, Wekby](../actors/apt-18-dynamite-panda-wekby.md)
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Dust Storm](../actors/dust-storm.md)
  - +16 more groups
- **[Poison Ivy](../tools/poison-ivy.md)**: used by **25** threat actors.
  Other groups using this tool:
  - [Anchor Panda, APT 14](../actors/anchor-panda-apt-14.md)
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 6](../actors/apt-6.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Bookworm](../actors/bookworm.md)
  - [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
  - [DragonOK](../actors/dragonok.md)
  - +16 more groups
- **[gsecdump](../tools/gsecdump.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Night Dragon](../actors/night-dragon.md)
  - [Suckfly](../actors/suckfly.md)
  - [TaskMasters](../actors/taskmasters.md)
- **[Enfal](../tools/enfal.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Vicious Panda](../actors/vicious-panda.md)
- **[Leo RAT](../tools/leo-rat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Paladin RAT](../tools/paladin-rat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[pgift](../tools/pgift.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Pitty](../tools/pitty.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2011', 'activity': 'Operation “The Eye of the Tiger”\nhttps://paper.seebug.org/papers/APT/APT_CyberCriminal_Campagin/2014/2014.07.11.Pitty_Tiger/Pitty_Tiger_Final_Report.pdf'}
- {'date': '2014-06', 'activity': 'We discovered this malware sample in June 2014, leading to a command & control (c&c) server still in activity.\nOur researches around the malware family revealed the “Pitty Tiger” group has been active since 2011, yet we found traces which makes us believe the group is active since 2010.\nhttp://blog.cassidiancybersecurity.com/post/2014/07/The-Eye-of-the-Tiger2'}
- {'date': '2014-07', 'activity': 'During the last month, McAfee Labs researchers have uncovered targeted attacks carried out via spear phishing email against a French company. We have seen email sent to a large group of individuals in the organization.\nhttps://securingtomorrow.mcafee.com/other-blogs/mcafee-labs/targeted-attacks-on-french-company-exploit-multiple-word-vulnerabilities/'}
- {'date': '2014', 'activity': 'In a recent attack against a French company, the attackers sent simple, straightforward messages in English and French from free email addresses using names of actual employees of the targeted company.\nhttps://www.fireeye.com/blog/threat-research/2014/07/spy-of-the-tiger.html'}

## Countries
- China

## Sectors
- Defense
- Government
- Telecommunications
- Web development

## References
- None

## Graph Relationships
- USES -> tool: `enfal`
- USES -> tool: `gh0st-rat`
- USES -> tool: `gsecdump`
- USES -> tool: `leo-rat`
- USES -> tool: `mimikatz`
- USES -> tool: `paladin-rat`
- USES -> tool: `pgift`
- USES -> tool: `pitty`
- USES -> tool: `poison-ivy`
- RELATED_TO -> operation: `date-2011-activity-operation-the-eye-of-the-tiger-nhttps-paper-seebug-org-papers-ap-4450573bbe9c`
- RELATED_TO -> operation: `date-2014-06-activity-we-discovered-this-malware-sample-in-june-2014-leading-to-a-c-10b38445890f`
- RELATED_TO -> operation: `date-2014-07-activity-during-the-last-month-mcafee-labs-researchers-have-uncovered-f33d9c78a7e2`
- RELATED_TO -> operation: `date-2014-activity-in-a-recent-attack-against-a-french-company-the-attackers-sent-s-53500943a087`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `web-development`
- OPERATES_IN -> country: `china`

