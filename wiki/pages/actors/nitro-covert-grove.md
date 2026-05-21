# Nitro, Covert Grove

## Aliases
- Nitro
- Covert Grove

## Description
(Symantec) The Nitro Attacks: Stealing Secrets from the Chemical Industry

The attackers have changed their targets over time. From late April to early May, the attackers focused on human rights related NGOs. They then moved on to the motor industry in late May. From June until mid-July no activity was detected. At this point, the current attack campaign against the chemical industry began. This particular attack has lasted much longer than previous attacks, spanning two and a half months.

A total of 29 companies in the chemical sector were confirmed to be targeted in this attack wave and another 19 in various other sectors, primarily the defense sector, were seen to be affected as well. These 48 companies are the minimum number of companies targeted and likely other companies were also targeted. In a recent two week period, 101 unique IP addresses contacted a command and control server with traffic consistent with an infected machine. These Ips represented 52 different unique Internet Service Providers or organizations in 20 countries.

Nitro may be related to {{APT 18, Dynamite Panda, Wekby}}.

## Motivation
- Information theft and espionage

## Known Tools
- [Gh0st RAT](../tools/gh0st-rat.md) (used by 25 threat actors)
- [Poison Ivy](../tools/poison-ivy.md) (used by 25 threat actors)
- [PCClient](../tools/pcclient.md) (used by 1 threat actors)
- [Spindest](../tools/spindest.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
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
- **[PCClient](../tools/pcclient.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Spindest](../tools/spindest.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2014-07', 'activity': 'New Indicators of Compromise found\nHistorically, Nitro is known for targeted spear phishing campaigns and using Poison Ivy malware, which was not seen in these attacks. Since at least 2013, Nitro appears to have somewhat modified their malware and delivery methods to include Spindest and legitimate compromised websites, as reported by Cyber Squared’s TCIRT.\nhttps://unit42.paloaltonetworks.com/new-indicators-compromise-apt-group-nitro-uncovered/'}

## Countries
- China

## Sectors
- Automotive
- Chemical
- NGOs
- Technology

## References
- https://www.symantec.com/content/en/us/enterprise/media/security_response/whitepapers/the_nitro_attacks.pdf
- https://blog.trendmicro.com/trendlabs-security-intelligence/the-significance-of-the-nitro-attacks/

## Graph Relationships
- USES -> tool: `gh0st-rat`
- USES -> tool: `pcclient`
- USES -> tool: `poison-ivy`
- USES -> tool: `spindest`
- RELATED_TO -> operation: `date-2014-07-activity-new-indicators-of-compromise-found-nhistorically-nitro-is-kno-e431a173aac2`
- TARGETS -> sector: `automotive`
- TARGETS -> sector: `chemical`
- TARGETS -> sector: `ngos`
- TARGETS -> sector: `technology`
- OPERATES_IN -> country: `china`

