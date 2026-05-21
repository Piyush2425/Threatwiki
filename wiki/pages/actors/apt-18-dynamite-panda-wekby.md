# APT 18, Dynamite Panda, Wekby

## Aliases
- APT 18
- Dynamite Panda
- TG-0416
- Wekby
- Scandium
- Satin Typhoon
- Red Wraith
- SILVERVIPER
- G0026

## Description
Wekby was described by Palo Alto Networks in a 2016 report as: ‘Wekby is a group that has been active for a number of years, targeting various industries such as healthcare, telecommunications, aerospace, defense, and high tech. The group is known to leverage recently released exploits very shortly after those exploits are available, such as in the case of {{Hacking Team}}’s Flash zero-day exploit.’

This threat group has been seen since 2009.

APT 18 may be related to {{Night Dragon}} and/or {{Nitro, Covert Grove}}.

## Motivation
- Information theft and espionage

## Known Tools
- [Gh0st RAT](../tools/gh0st-rat.md) (used by 25 threat actors)
- [AtNow](../tools/atnow.md) (used by 6 threat actors)
- [HTTPBrowser](../tools/httpbrowser.md) (used by 2 threat actors)
- [0-day-exploits-for-flash](../tools/0-day-exploits-for-flash.md) (used by 1 threat actors)
- [hcdLoader](../tools/hcdloader.md) (used by 1 threat actors)
- [Pisloader](../tools/pisloader.md) (used by 1 threat actors)
- [StickyFingers](../tools/stickyfingers.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Gh0st RAT](../tools/gh0st-rat.md)**: used by **25** threat actors.
  Other groups using this tool:
  - [Anchor Panda, APT 14](../actors/anchor-panda-apt-14.md)
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Dust Storm](../actors/dust-storm.md)
  - [Earth Berberoka](../actors/earth-berberoka.md)
  - +16 more groups
- **[AtNow](../tools/atnow.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [Cobalt Group](../actors/cobalt-group.md)
  - [RTM](../actors/rtm.md)
  - [TaskMasters](../actors/taskmasters.md)
- **[HTTPBrowser](../tools/httpbrowser.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
- **[0-day-exploits-for-flash](../tools/0-day-exploits-for-flash.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[hcdLoader](../tools/hcdloader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Pisloader](../tools/pisloader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[StickyFingers](../tools/stickyfingers.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2014-04', 'activity': 'Community Health Systems data breach\nhttps://threatpost.com/apt-gang-branches-out-to-medical-espionage-in-community-health-breach/107828/\nhttps://www.venafi.com/blog/infographic-how-an-attack-by-a-cyber-espionage-operator-bypassed-security-controls'}
- {'date': '2015-06', 'activity': 'Attacks using DNS Requests as Command and Control Mechanism\nMethod: Phishing with obfuscated variants of the HTTPBrowser tool.\nhttps://www.anomali.com/blog/evasive-maneuvers-the-wekby-group-attempts-to-evade-analysis-via-custom-rop\nhttps://www.fireeye.com/blog/threat-research/2015/07/demonstrating_hustle.html'}
- {'date': '2016-05', 'activity': 'Attacks using DNS Requests as Command and Control Mechanism\nTarget: Organizations in the USA.\nMethod: Phishing with Pisloader dropper.\nhttps://unit42.paloaltonetworks.com/unit42-new-wekby-attacks-use-dns-requests-as-command-and-control-mechanism/'}

## Countries
- China

## Sectors
- Aerospace
- Construction
- Defense
- Education
- Engineering
- Healthcare
- High-Tech
- Telecommunications
- Transportation
- Biotechnology

## References
- None

## Graph Relationships
- USES -> tool: `atnow`
- USES -> tool: `gh0st-rat`
- USES -> tool: `hcdloader`
- USES -> tool: `httpbrowser`
- USES -> tool: `pisloader`
- USES -> tool: `stickyfingers`
- USES -> tool: `0-day-exploits-for-flash`
- RELATED_TO -> operation: `date-2014-04-activity-community-health-systems-data-breach-nhttps-threatpost-com-ap-8c7b3097c14c`
- RELATED_TO -> operation: `date-2015-06-activity-attacks-using-dns-requests-as-command-and-control-mechanism-n-6f9044917dd7`
- RELATED_TO -> operation: `date-2016-05-activity-attacks-using-dns-requests-as-command-and-control-mechanism-n-6528bd01ee7f`
- TARGETS -> sector: `aerospace`
- TARGETS -> sector: `construction`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `education`
- TARGETS -> sector: `engineering`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `high-tech`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `transportation`
- TARGETS -> sector: `biotechnology`
- OPERATES_IN -> country: `china`

