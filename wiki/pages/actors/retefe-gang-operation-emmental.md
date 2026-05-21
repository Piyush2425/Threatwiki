# Retefe Gang, Operation Emmental

## Aliases
- Retefe Gang
- Operation Emmental

## Description
(GovCERT.ch) Surprisingly, there is a lot of media attention going on at the moment on a macOS malware called OSX/Dok. In the recent weeks, various anti-virus vendors and security researchers published blog posts on this threat, presenting their analysis and findings. While some findings where very interesting, others were misleading or simply wrong.

We don’t know where the sudden media interest and the attention from anti-virus vendors on this threat actor are coming from. As a matter of fact, the threat actor behind OSX/Dok, which we call the the Retefe gang or Operation Emmental, has already been around for many years and GovCERT.ch is tracking their activities since the very beginning (2013). The purpose of this blog post is to put the puzzle pieces together and trying to bust some of the myths that have made the round in the media recently.

## Motivation
- Financial crime

## Known Tools
- [Citadel](../tools/citadel.md) (used by 2 threat actors)
- [Retefe](../tools/retefe.md) (used by 1 threat actors)
- [Retefe (Android)](../tools/retefe-android.md) (used by 1 threat actors)
- [Tinba](../tools/tinba.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Citadel](../tools/citadel.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [MoneyTaker](../actors/moneytaker.md)
- **[Retefe](../tools/retefe.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Retefe (Android)](../tools/retefe-android.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Tinba](../tools/tinba.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Russia

## Sectors
- Financial

## References
- https://www.govcert.ch/blog/the-retefe-saga/
- https://www.trendmicro.de/cloud-content/us/pdfs/security-intelligence/white-papers/wp-finding-holes-operation-emmental.pdf

## Graph Relationships
- USES -> tool: `citadel`
- USES -> tool: `retefe`
- USES -> tool: `retefe-android`
- USES -> tool: `tinba`
- TARGETS -> sector: `financial`
- OPERATES_IN -> country: `russia`

