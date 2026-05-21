# Operation Epic Manchego

## Aliases
- None

## Description
(NVISIO) In July 2020, NVISO detected a set of malicious Excel documents, also known as “maldocs”, that deliver malware through VBA-activated spreadsheets. While the malicious VBA code and the dropped payloads were something we had seen before, it was the specific way in which the Excel documents themselves were created that caught our attention.

The creators of the malicious Excel documents used a technique that allows them to create macro-laden Excel workbooks, without actually using Microsoft Office. As a side effect of this particular way of working, the detection rate for these documents is typically lower than for standard maldocs.

## Motivation
- Information theft and espionage

## Known Tools
- [njRAT](../tools/njrat.md) (used by 22 threat actors)
- [Agent Tesla](../tools/agent-tesla.md) (used by 7 threat actors)
- [AZORult](../tools/azorult.md) (used by 4 threat actors)
- [Formbook](../tools/formbook.md) (used by 4 threat actors)
- [Matiex](../tools/matiex.md) (used by 1 threat actors)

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
- **[Agent Tesla](../tools/agent-tesla.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [OPERA1ER](../actors/opera1er.md)
  - [RATicate](../actors/raticate.md)
  - [Sweed](../actors/sweed.md)
  - [TA2541](../actors/ta2541.md)
- **[AZORult](../tools/azorult.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [FIN11](../actors/fin11.md)
  - [TA516](../actors/ta516.md)
  - [TA558](../actors/ta558.md)
- **[Formbook](../tools/formbook.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Cobalt Group](../actors/cobalt-group.md)
  - [RATicate](../actors/raticate.md)
  - [Sweed](../actors/sweed.md)
- **[Matiex](../tools/matiex.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- None

## References
- https://blog.nviso.eu/2020/09/01/epic-manchego-atypical-maldoc-delivery-brings-flurry-of-infostealers/

## Graph Relationships
- USES -> tool: `agent-tesla`
- USES -> tool: `azorult`
- USES -> tool: `formbook`
- USES -> tool: `matiex`
- USES -> tool: `njrat`
- OPERATES_IN -> country: `unknown`

