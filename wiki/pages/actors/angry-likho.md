# Angry Likho

## Aliases
- None

## Description
(Kaspersky) Angry Likho (referred to as Sticky Werewolf by some vendors) is an APT group we’ve been monitoring since 2023. It bears a strong resemblance to {{Awaken Likho}}, which we’ve analyzed before, so we classified it within the Likho malicious activity cluster. However, Angry Likho’s attacks tend to be targeted, with a more compact infrastructure, a limited range of implants, and a focus on employees of large organizations, including government agencies and their contractors. Given that the bait files are written in fluent Russian, we infer that the attackers are likely native Russian speakers.

We’ve identified hundreds of victims of this attack in Russia, several in Belarus, and additional incidents in other countries. We believe that the attackers are primarily targeting organizations in Russia and Belarus, while the other victims were incidental—perhaps researchers using sandbox environments or exit nodes of Tor and VPN networks.

## Motivation
- Information theft and espionage

## Known Tools
- [LummaC2](../tools/lummac2.md) (used by 4 threat actors)

## Threat Actor Interconnection Index
- **[LummaC2](../tools/lummac2.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [CoralRaider](../actors/coralraider.md)
  - [Scattered Spider](../actors/scattered-spider.md)
  - [Scully Spider, TA547](../actors/scully-spider-ta547.md)

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Government

## References
- https://securelist.com/angry-likho-apt-attacks-with-lumma-stealer/115663/

## Graph Relationships
- USES -> tool: `lummac2`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `unknown`

