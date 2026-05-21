# Agrius

## Aliases
- DEV-0227
- BlackShadow
- SharpBoys
- AMERICIUM
- Pink Sandstorm
- Agonizing Serpens
- Spectral Kitten

## Description
(SentinelLabs) A new threat actor SentinelLabs track as Agrius was observed operating in Israel beginning in 2020. An analysis of what at first sight appeared to be a ransomware attack revealed new variants of wipers that were deployed in a set of destructive attacks against Israeli targets. The operators behind the attacks intentionally masked their activity as ransomware attacks.

## Motivation
- Information theft and espionage
- Sabotage and destruction

## Known Tools
- [ASPXSpy](../tools/aspxspy.md) (used by 10 threat actors)
- [Apostle](../tools/apostle.md) (used by 1 threat actors)
- [BFG Agonizer Wiper](../tools/bfg-agonizer-wiper.md) (used by 1 threat actors)
- [DEADWOOD](../tools/deadwood.md) (used by 1 threat actors)
- [Fantasy](../tools/fantasy.md) (used by 1 threat actors)
- [IPsec Helper](../tools/ipsec-helper.md) (used by 1 threat actors)
- [Moneybird](../tools/moneybird.md) (used by 1 threat actors)
- [MultiLayer Wiper](../tools/multilayer-wiper.md) (used by 1 threat actors)
- [PartialWasher Wiper](../tools/partialwasher-wiper.md) (used by 1 threat actors)
- [Sqlextractor](../tools/sqlextractor.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[ASPXSpy](../tools/aspxspy.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Chafer, APT 39](../actors/chafer-apt-39.md)
  - [Dalbit](../actors/dalbit.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Gelsemium](../actors/gelsemium.md)
  - [Night Dragon](../actors/night-dragon.md)
  - [TaskMasters](../actors/taskmasters.md)
  - [Turla, Waterbug, Venomous Bear](../actors/turla-waterbug-venomous-bear.md)
  - +1 more groups
- **[Apostle](../tools/apostle.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[BFG Agonizer Wiper](../tools/bfg-agonizer-wiper.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DEADWOOD](../tools/deadwood.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Fantasy](../tools/fantasy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[IPsec Helper](../tools/ipsec-helper.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Moneybird](../tools/moneybird.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MultiLayer Wiper](../tools/multilayer-wiper.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PartialWasher Wiper](../tools/partialwasher-wiper.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Sqlextractor](../tools/sqlextractor.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2022-02', 'activity': 'Fantasy – a new Agrius wiper deployed through a supply‑chain attack\nhttps://www.welivesecurity.com/2022/12/07/fantasy-new-agrius-wiper-supply-chain-attack/'}
- {'date': '2023-05', 'activity': 'Agrius Deploys Moneybird in Targeted Attacks Against Israeli Organizations\nhttps://research.checkpoint.com/2023/agrius-deploys-moneybird-in-targeted-attacks-against-israeli-organizations/'}

## Countries
- Iran

## Sectors
- None

## References
- https://assets.sentinelone.com/sentinellabs/evol-agrius

## Graph Relationships
- USES -> tool: `apostle`
- USES -> tool: `aspxspy`
- USES -> tool: `bfg-agonizer-wiper`
- USES -> tool: `deadwood`
- USES -> tool: `fantasy`
- USES -> tool: `ipsec-helper`
- USES -> tool: `moneybird`
- USES -> tool: `multilayer-wiper`
- USES -> tool: `partialwasher-wiper`
- USES -> tool: `sqlextractor`
- RELATED_TO -> operation: `date-2022-02-activity-fantasy-a-new-agrius-wiper-deployed-through-a-supply-chain-at-29b807379afc`
- RELATED_TO -> operation: `date-2023-05-activity-agrius-deploys-moneybird-in-targeted-attacks-against-israeli-21a72ccca812`
- OPERATES_IN -> country: `iran`

