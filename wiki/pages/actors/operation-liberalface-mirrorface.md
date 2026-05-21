# Operation LiberalFace, MirrorFace

## Aliases
- Operation LiberalFace
- MirrorFace

## Description
(ESET) ESET researchers discovered a spearphishing campaign, launched in the weeks leading up to the Japanese House of Councillors election in July 2022, by the APT group that ESET Research tracks as MirrorFace. The campaign, which we have named Operation LiberalFace, targeted Japanese political entities; our investigation revealed that the members of a specific political party were of particular focus in this campaign. ESET Research unmasked details about this campaign and the APT group behind it at the AVAR 2022 conference at the beginning of this month.

This campaign may have been performed by {{Stone Panda, APT 10, menuPass}}.

## Motivation
- Information theft and espionage

## Known Tools
- [AsyncRAT](../tools/asyncrat.md) (used by 10 threat actors)
- [Anel](../tools/anel.md) (used by 2 threat actors)
- [LODEINFO](../tools/lodeinfo.md) (used by 2 threat actors)
- [MirrorStealer](../tools/mirrorstealer.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[AsyncRAT](../tools/asyncrat.md)**: used by **10** threat actors.
  Other groups using this tool:
  - [Blind Eagle](../actors/blind-eagle.md)
  - [CoralRaider](../actors/coralraider.md)
  - [Earth Berberoka](../actors/earth-berberoka.md)
  - [Operation Comando](../actors/operation-comando.md)
  - [Operation Layover](../actors/operation-layover.md)
  - [Operation Spalax](../actors/operation-spalax.md)
  - [TA2541](../actors/ta2541.md)
  - [TA558](../actors/ta558.md)
  - +1 more groups
- **[Anel](../tools/anel.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
- **[LODEINFO](../tools/lodeinfo.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Stone Panda, APT 10, menuPass](../actors/stone-panda-apt-10-menupass.md)
- **[MirrorStealer](../tools/mirrorstealer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2024-08', 'activity': 'Operation “AkaiRyū”\nMirrorFace invites Europe to Expo 2025 and revives ANEL backdoor\nhttps://www.welivesecurity.com/en/eset-research/operation-akairyu-mirrorface-invites-europe-expo-2025-revives-anel-backdoor/'}

## Countries
- China

## Sectors
- Government

## References
- https://www.welivesecurity.com/2022/12/14/unmasking-mirrorface-operation-liberalface-targeting-japanese-political-entities/
- https://www.bleepingcomputer.com/news/security/mirrorface-hackers-targeting-japanese-govt-politicians-since-2019/

## Graph Relationships
- USES -> tool: `anel`
- USES -> tool: `asyncrat`
- USES -> tool: `lodeinfo`
- USES -> tool: `mirrorstealer`
- RELATED_TO -> operation: `date-2024-08-activity-operation-akairy-nmirrorface-invites-europe-to-expo-2025-and-acdc787742e7`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `china`

