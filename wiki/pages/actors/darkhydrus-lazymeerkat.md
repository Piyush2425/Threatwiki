# DarkHydrus, LazyMeerkat

## Aliases
- DarkHydrus
- LazyMeerkat
- ATK 77
- Obscure Serpens
- G0079

## Description
DarkHydrus is a threat group that has targeted government agencies and educational institutions in the Middle East since at least 2016. The group heavily leverages open-source tools and custom payloads for carrying out attacks.

Some analysts track Dark Hydrus, {{APT 19, Deep Panda, C0d0so0}} and {{Turbine Panda, APT 26, Shell Crew, WebMasters, KungFu Kittens}} as the same group, but it is unclear from open source information if the groups are the same.

## Motivation
- Information theft and espionage

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [Mimikatz](../tools/mimikatz.md) (used by 62 threat actors)
- [Phishery](../tools/phishery.md) (used by 2 threat actors)
- [RogueRobin](../tools/roguerobin.md) (used by 1 threat actors)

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
- **[Phishery](../tools/phishery.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
- **[RogueRobin](../tools/roguerobin.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2018-06', 'activity': 'On June 24, 2018, Unit 42 observed DarkHydrus carrying out a credential harvesting attack on an educational institution in the Middle East. The attack involved a spear-phishing email with a subject of “Project Offer” and a malicious Word document as an attachment.\nhttps://unit42.paloaltonetworks.com/unit42-darkhydrus-uses-phishery-harvest-credentials-middle-east/'}
- {'date': '2018-07', 'activity': 'Attack on Middle East Government\nThis attack diverged from previous attacks we observed from this group as it involved spear-phishing emails sent to targeted organizations with password protected RAR archive attachments that contained malicious Excel Web Query files (.iqy).\nhttps://unit42.paloaltonetworks.com/unit42-new-threat-actor-group-darkhydrus-targets-middle-east-government/'}
- {'date': '2019-01', 'activity': 'New Attacks in the Middle East\n360 Threat Intelligence Center captured several lure Excel documents written in Arabic in January 9, 2019. A backdoor dropped by macro in the lure documents can communicate with C2 server through DNS tunnel, as well as Google Drive API.\nhttps://ti.360.net/blog/articles/latest-target-attack-of-darkhydruns-group-against-middle-east-en/\nhttps://unit42.paloaltonetworks.com/darkhydrus-delivers-new-trojan-that-can-use-google-drive-for-c2-communications/'}

## Countries
- Iran

## Sectors
- Education
- Government

## References
- https://unit42.paloaltonetworks.com/unit42-new-threat-actor-group-darkhydrus-targets-middle-east-government/

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `mimikatz`
- USES -> tool: `phishery`
- USES -> tool: `roguerobin`
- RELATED_TO -> operation: `date-2018-06-activity-on-june-24-2018-unit-42-observed-darkhydrus-carrying-out-a-cr-03dde9281c9f`
- RELATED_TO -> operation: `date-2018-07-activity-attack-on-middle-east-government-nthis-attack-diverged-from-p-424b7f024243`
- RELATED_TO -> operation: `date-2019-01-activity-new-attacks-in-the-middle-east-n360-threat-intelligence-cente-83f5ac51d04c`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `iran`

