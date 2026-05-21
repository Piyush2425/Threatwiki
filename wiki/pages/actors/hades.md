# Hades

## Aliases
- None

## Description
(Kaspersky) In March 2018 we published our research on Olympic Destroyer, an advanced attack that hit organizers, suppliers and partners of the Winter Olympic Games 2018 held in Pyeongchang, South Korea. Olympic Destroyer was a cyber-sabotage attack based on the spread of a destructive network worm. The sabotage stage was preceded by reconnaissance and infiltration into target networks to select the best launchpad for the self-replicating and self-modifying destructive malware.

We are calling the actor behind the Olympic Destroyer attack – “Hades”. We have previously emphasized that Hades is different from other threat actors because the whole attack was a masterful operation in deception. Despite that, the attackers made serious mistakes, which helped us to spot and prove the forgery of rare attribution artefacts. The attackers behind Olympic Destroyer forged automatically generated signatures, known as Rich Header, to make it look like the malware was produced by {{Lazarus Group, Hidden Cobra, Labyrinth Chollima}} APT, an actor widely believed to be associated with North Korea. If this is new to the reader, we recommend a separate blog dedicated to the analysis of this forgery.

Some of the TTPs and operational security used by Hades during the Olympic Destroyer attack bear a certain resemblance to {{Sofacy, APT 28, Fancy Bear, Sednit}} APT group activity. When it comes to false flags, mimicking TTPs is much harder than tampering with technical artefacts. It implies a deep knowledge of how the actor being mimicked operates as well as operational adaptation to these new TTPs. However, it is important to remember that Hades can be considered a master in the use of false flags: for now we assess that connection with low to moderate confidence.

## Motivation
- Sabotage and destruction
- Financial crime

## Known Tools
- [Gold Dragon](../tools/gold-dragon.md) (used by 2 threat actors)
- [Brave Prince](../tools/brave-prince.md) (used by 1 threat actors)
- [Olympic Destroyer](../tools/olympic-destroyer.md) (used by 1 threat actors)
- [RunningRAT](../tools/runningrat.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Gold Dragon](../tools/gold-dragon.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Kimsuky, Velvet Chollima](../actors/kimsuky-velvet-chollima.md)
- **[Brave Prince](../tools/brave-prince.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Olympic Destroyer](../tools/olympic-destroyer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[RunningRAT](../tools/runningrat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2019-06', 'activity': 'Hades, the actor behind Olympic Destroyer is still alive\nhttps://securelist.com/olympic-destroyer-is-still-alive/86169/'}
- {'date': '2020-02', 'activity': 'Operation “TrickyMouse”\nAttacks pretend to be from the Center for Public Health of the Ministry of Health of Ukraine and deliver bait document containing the latest news regarding #COVID-19. A backdoor written in C# gets dropped by malicious macro code to perform remote control.\nhttps://twitter.com/RedDrip7/status/1230683740508000256\nhttps://mp.weixin.qq.com/s/o6KC0k43AuOY5F8FKGbmMg'}

## Countries
- Russia

## Sectors
- Financial
- Government
- Healthcare

## References
- https://securelist.com/olympicdestroyer-is-here-to-trick-the-industry/84295/

## Graph Relationships
- USES -> tool: `brave-prince`
- USES -> tool: `gold-dragon`
- USES -> tool: `olympic-destroyer`
- USES -> tool: `runningrat`
- RELATED_TO -> operation: `date-2019-06-activity-hades-the-actor-behind-olympic-destroyer-is-still-alive-nhttp-a11f3853143c`
- RELATED_TO -> operation: `date-2020-02-activity-operation-trickymouse-nattacks-pretend-to-be-from-the-center-dcdf40a445c7`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- OPERATES_IN -> country: `russia`

