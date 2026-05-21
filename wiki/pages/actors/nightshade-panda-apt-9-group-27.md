# Nightshade Panda, APT 9, Group 27

## Aliases
- Nightshade Panda
- APT 9
- Group 27
- FlowerLady
- FlowerShow

## Description
(Softpedia) Arbor’s ASERT team is now reporting that, after looking deeper at that particular campaign, and by exposing a new trail in the group’s activities, they managed to identify a new RAT that was undetectable at that time by most antivirus vendors.

Named Trochilus, this new RAT was part of Group 27’s malware portfolio that included six other malware strains, all served together or in different combinations, based on the data that needed to be stolen from each victim.

This collection of malware, dubbed the Seven Pointed Dagger by ASERT experts, included two different PlugX versions, two different Trochilus RAT versions, one version of the 3012 variant of the 9002 RAT, one EvilGrab RAT version, and one unknown piece of malware, which the team has not entirely decloaked just yet.

## Motivation
- Information theft and espionage

## Known Tools
- [PlugX](../tools/plugx.md) (used by 39 threat actors)
- [Poison Ivy](../tools/poison-ivy.md) (used by 25 threat actors)
- [9002 RAT](../tools/9002-rat.md) (used by 9 threat actors)
- [Trochilus RAT](../tools/trochilus-rat.md) (used by 5 threat actors)
- [EvilGrab RAT](../tools/evilgrab-rat.md) (used by 2 threat actors)
- [3102 RAT](../tools/3102-rat.md) (used by 1 threat actors)
- [MoonWind RAT](../tools/moonwind-rat.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[PlugX](../tools/plugx.md)**: used by **39** threat actors.
  Other groups using this tool:
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Barium](../actors/barium.md)
  - +30 more groups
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
- **[9002 RAT](../tools/9002-rat.md)**: used by **9** threat actors.
  Other groups using this tool:
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Bronze Butler, Tick, RedBaldNight, Stalker Panda](../actors/bronze-butler-tick-redbaldnight-stalker-panda.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Operation Red Signature](../actors/operation-red-signature.md)
  - [Space Pirates](../actors/space-pirates.md)
- **[Trochilus RAT](../tools/trochilus-rat.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [Earth Berberoka](../actors/earth-berberoka.md)
  - [Space Pirates](../actors/space-pirates.md)
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
- **[EvilGrab RAT](../tools/evilgrab-rat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
- **[3102 RAT](../tools/3102-rat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MoonWind RAT](../tools/moonwind-rat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2015-05', 'activity': 'Operation “Seven Pointed Dagger”\nDuring that campaign, the threat actor identified as Group 27 used watering hole attacks on official Myanmar government websites to infect unsuspecting users with the PlugX malware (an RAT) when accessing information on the upcoming Myanmar elections.\nhttps://news.softpedia.com/news/trochilus-rat-evades-antivirus-detection-used-for-cyber-espionage-in-south-east-asia-498776.shtml\nhttps://unit42.paloaltonetworks.com/evilgrab-delivered-by-watering-hole-attack-on-president-of-myanmars-website/\nhttp://pages.arbornetworks.com/rs/082-KNA-087/images/ASERT%20Threat%20Intelligence%20Brief%202015-05%20PlugX%20Threat%20Activity%20in%20Myanmar.pdf'}
- {'date': '2015-05', 'activity': 'Chinese Actors Use ‘3102’ Malware in Attacks on US Government and EU Media\nhttps://unit42.paloaltonetworks.com/chinese-actors-use-3102-malware-in-attacks-on-us-government-and-eu-media/'}
- {'date': '2016-09', 'activity': 'From September 2016 through late November 2016, a threat actor group used both the Trochilus RAT and a newly idenfied RAT we’ve named MoonWind to target organizations in Thailand, including a utility organization. We chose the name ‘MoonWind’ based on debugging strings we saw within the samples, as well as the compiler used to generate the samples. The attackers compromised two legitimate Thai websites to host the malware, which is a tactic this group has used in the past.\nhttps://unit42.paloaltonetworks.com/unit42-trochilus-rat-new-moonwind-rat-used-attack-thai-utility-organizations/'}

## Countries
- China

## Sectors
- Energy
- Government
- Media
- Utilities

## References
- None

## Graph Relationships
- USES -> tool: `3102-rat`
- USES -> tool: `9002-rat`
- USES -> tool: `evilgrab-rat`
- USES -> tool: `moonwind-rat`
- USES -> tool: `plugx`
- USES -> tool: `poison-ivy`
- USES -> tool: `trochilus-rat`
- RELATED_TO -> operation: `date-2015-05-activity-operation-seven-pointed-dagger-nduring-that-campaign-the-thre-322d97d98135`
- RELATED_TO -> operation: `date-2015-05-activity-chinese-actors-use-3102-malware-in-attacks-on-us-government-a-c746229b581a`
- RELATED_TO -> operation: `date-2016-09-activity-from-september-2016-through-late-november-2016-a-threat-actor-bb8c6872705b`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `government`
- TARGETS -> sector: `media`
- TARGETS -> sector: `utilities`
- OPERATES_IN -> country: `china`

