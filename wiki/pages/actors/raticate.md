# RATicate

## Aliases
- None

## Description
(Sophos) In a series of malspam campaigns dating back to November of 2019, an unidentified group sent out waves of installers that drop remote administration tool (RAT) and information stealing malware on victims’ computers.

We’ve identified five separate campaigns between November, 2019 and January, 2020 in which the payloads used similar packing code and pointed to the same command and control (C&C) infrastructure. The campaigns targeted industrial companies in Europe, the Middle East, and the Republic of Korea. This leads us to believe that they are all the work of the same actors—a group we’ve dubbed RATicate.

A new campaign we believe connected to the same actors leverages concern about the global COVID-19 pandemic to convince victims to open the payloads. This is a shift in tactics, but we suspect that this group constantly changes the way they deploy malware—and that the group has conducted campaigns prior to this past November.

## Motivation
- Information theft and espionage

## Known Tools
- [njRAT](../tools/njrat.md) (used by 22 threat actors)
- [RemcosRAT](../tools/remcosrat.md) (used by 12 threat actors)
- [Agent Tesla](../tools/agent-tesla.md) (used by 7 threat actors)
- [NetWire RC](../tools/netwire-rc.md) (used by 7 threat actors)
- [LokiBot](../tools/lokibot.md) (used by 5 threat actors)
- [Formbook](../tools/formbook.md) (used by 4 threat actors)
- [NSIS](../tools/nsis.md) (used by 3 threat actors)
- [GuLoader](../tools/guloader.md) (used by 2 threat actors)
- [BetaBot](../tools/betabot.md) (used by 1 threat actors)
- [BlackRAT](../tools/blackrat.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[njRAT](../tools/njrat.md)**: used by **22** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Goldmouse, APT-C-27](../actors/goldmouse-apt-c-27.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Group5](../actors/group5.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - +13 more groups
- **[RemcosRAT](../tools/remcosrat.md)**: used by **12** threat actors.
  Other groups using this tool:
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Gamaredon Group](../actors/gamaredon-group.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - [OPERA1ER](../actors/opera1er.md)
  - [Operation Comando](../actors/operation-comando.md)
  - [Operation Spalax](../actors/operation-spalax.md)
  - +3 more groups
- **[Agent Tesla](../tools/agent-tesla.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [OPERA1ER](../actors/opera1er.md)
  - [Operation Epic Manchego](../actors/operation-epic-manchego.md)
  - [Sweed](../actors/sweed.md)
  - [TA2541](../actors/ta2541.md)
- **[NetWire RC](../tools/netwire-rc.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [OPERA1ER](../actors/opera1er.md)
  - [Operation Armor Piercer](../actors/operation-armor-piercer.md)
  - [PassCV](../actors/passcv.md)
  - [TA2541](../actors/ta2541.md)
- **[LokiBot](../tools/lokibot.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [El Machete](../actors/el-machete.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Patchwork, Dropping Elephant](../actors/patchwork-dropping-elephant.md)
  - [Sweed](../actors/sweed.md)
- **[Formbook](../tools/formbook.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Cobalt Group](../actors/cobalt-group.md)
  - [Operation Epic Manchego](../actors/operation-epic-manchego.md)
  - [Sweed](../actors/sweed.md)
- **[NSIS](../tools/nsis.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Buhtrap, Ratopak Spider](../actors/buhtrap-ratopak-spider.md)
  - [Cobalt Group](../actors/cobalt-group.md)
- **[GuLoader](../tools/guloader.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [DarkCasino](../actors/darkcasino.md)
- **[BetaBot](../tools/betabot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[BlackRAT](../tools/blackrat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Industrial
- Manufacturing
- Media
- Telecommunications

## References
- https://news.sophos.com/en-us/2020/05/14/raticate/
- https://news.sophos.com/en-us/2020/07/14/raticate-rats-as-service-with-commercial-crypter/

## Graph Relationships
- USES -> tool: `agent-tesla`
- USES -> tool: `betabot`
- USES -> tool: `blackrat`
- USES -> tool: `formbook`
- USES -> tool: `guloader`
- USES -> tool: `lokibot`
- USES -> tool: `netwire-rc`
- USES -> tool: `njrat`
- USES -> tool: `nsis`
- USES -> tool: `remcosrat`
- TARGETS -> sector: `industrial`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `media`
- TARGETS -> sector: `telecommunications`
- OPERATES_IN -> country: `unknown`

