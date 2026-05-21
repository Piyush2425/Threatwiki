# FIN5

## Aliases
- G0053

## Description
FIN5 is a financially motivated threat group that has targeted personally identifiable information and payment card information. The group has been active since at least 2008 and has targeted the restaurant, gaming, and hotel industries. The group is made up of actors who likely speak Russian.

(DarkReading) No 0days. No spear-phishing, either: The cybercriminal group tied to numerous payment card breaches including Goodwill and best known by its so-called “RawPOS” malware employed legitimate user credentials to access its targets’ networks.

Researchers at FireEye here today shared their recent findings on this prolific and long-running cybercrime gang that has been the subject of multiple Visa security alerts to merchants. The RawPOS memory scraper malware has been infecting the lodging industry in epidemic proportions over the past year, and is considered one of the first memory scrapers to target point-of-sale systems.

FireEye has dubbed the cybercrime gang FIN5. “One of the most unique things about FIN5 is that in every intrusion we responded to where FIN5 has been active, legitimate access was identified. They had valid user credentials to remotely log into the network,” said Barry Vengerik, principal threat analyst at FireEye. “No sexy zero-days, no remote exploits – not even spear-phishing. They had credentials from somewhere.”

FIN5, which earlier this year was profiled by researchers at Trend Micro and has been in action since at least 2008, uses real credentials from the victim organization’s virtual private network, Remote Desktop Protocol, Citrix, or VNC. Vengerik says the attackers got those credentials via third parties associated with the victims’ POS systems.

## Motivation
- Financial crime

## Known Tools
- [Windows Credentials Editor](../tools/windows-credentials-editor.md) (used by 9 threat actors)
- [pwdump](../tools/pwdump.md) (used by 7 threat actors)
- [SDelete](../tools/sdelete.md) (used by 3 threat actors)
- [FLIPSIDE](../tools/flipside.md) (used by 1 threat actors)
- [RawPOS](../tools/rawpos.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Windows Credentials Editor](../tools/windows-credentials-editor.md)**: used by **9** threat actors.
  Other groups using this tool:
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [FIN6, Skeleton Spider](../actors/fin6-skeleton-spider.md)
  - [Gallium](../actors/gallium.md)
  - [Leviathan, APT 40, TEMP.Periscope](../actors/leviathan-apt-40-temp-periscope.md)
  - [Suckfly](../actors/suckfly.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
- **[pwdump](../tools/pwdump.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Comment Crew, APT 1](../actors/comment-crew-apt-1.md)
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
  - [TaskMasters](../actors/taskmasters.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
- **[SDelete](../tools/sdelete.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Boss Spider, Gold Lowell](../actors/boss-spider-gold-lowell.md)
  - [Cobalt Group](../actors/cobalt-group.md)
- **[FLIPSIDE](../tools/flipside.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[RawPOS](../tools/rawpos.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Gaming
- Hospitality

## References
- https://www.darkreading.com/analytics/prolific-cybercrime-gang-favors-legit-login-credentials/d/d-id/1322645

## Graph Relationships
- USES -> tool: `flipside`
- USES -> tool: `pwdump`
- USES -> tool: `rawpos`
- USES -> tool: `sdelete`
- USES -> tool: `windows-credentials-editor`
- TARGETS -> sector: `gaming`
- TARGETS -> sector: `hospitality`
- OPERATES_IN -> country: `unknown`

