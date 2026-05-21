# RedAlpha

## Aliases
- DeepCliff
- Red Dev 3

## Description
The original research from Citizen Lab did not give this group a name.

(Recorded Future) Recorded Future’s Insikt Group has identified two new cyberespionage campaigns targeting the Tibetan community over the past two years. The campaigns, which we are collectively naming RedAlpha, combine light reconnaissance, selective targeting, and diverse malicious tooling. We discovered this activity as the result of pivoting off of a new malware sample observed targeting the Tibetan community based in India.

Insikt Group’s analysis of infrastructure overlap among the new campaigns reveals wider targeting of the Chinese “Five Poisons,” in addition to South and Southeast Asian governments. Based on the campaign’s targeting of “Five Poisons”-related organizations, overlapping infrastructure, and links to malware used by other Chinese APTs uncovered during our research, we assess with medium confidence that the RedAlpha campaigns were conducted by a Chinese APT.

Infrastructure overlaps have been found with {{APT 17, Deputy Dog, Elderwood, Sneaky Panda}}, {{Icefog, Dagger Panda}} and {{NetTraveler, APT 21, Hammer Panda}}.

## Motivation
- Information theft and espionage

## Known Tools
- [Gh0st RAT](../tools/gh0st-rat.md) (used by 25 threat actors)
- [njRAT](../tools/njrat.md) (used by 22 threat actors)
- [FormerFirstRAT](../tools/formerfirstrat.md) (used by 5 threat actors)
- [a-vulnerability-in-ms-office](../tools/a-vulnerability-in-ms-office.md) (used by 1 threat actors)
- [NetHelp Infostealer](../tools/nethelp-infostealer.md) (used by 1 threat actors)
- [RedAlpha](../tools/redalpha.md) (used by 1 threat actors)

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
- **[FormerFirstRAT](../tools/formerfirstrat.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [Bookworm](../actors/bookworm.md)
  - [DragonOK](../actors/dragonok.md)
  - [Samurai Panda](../actors/samurai-panda.md)
  - [Turbine Panda, APT 26, Shell Crew, WebMasters, KungFu Kittens](../actors/turbine-panda-apt-26-shell-crew-webmasters-kungfu-kittens.md)
- **[a-vulnerability-in-ms-office](../tools/a-vulnerability-in-ms-office.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[NetHelp Infostealer](../tools/nethelp-infostealer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[RedAlpha](../tools/redalpha.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2017', 'activity': 'RedAlpha: New Campaigns Discovered Targeting the Tibetan Community\nhttps://www.recordedfuture.com/redalpha-cyber-campaigns/\nhttps://go.recordedfuture.com/hubfs/reports/cta-2018-0626.pdf'}
- {'date': '2021', 'activity': 'RedAlpha Conducts Multi-Year Credential Theft Campaign Targeting Global Humanitarian, Think Tank, and Government Organizations\nhttps://go.recordedfuture.com/hubfs/reports/ta-2022-0816.pdf'}

## Countries
- China

## Sectors
- Government
- the Tibetan and Uyghur communities and Falun Gong supporters

## References
- https://citizenlab.ca/2018/01/spying-on-a-budget-inside-a-phishing-operation-with-targets-in-the-tibetan-community/

## Graph Relationships
- USES -> tool: `formerfirstrat`
- USES -> tool: `gh0st-rat`
- USES -> tool: `nethelp-infostealer`
- USES -> tool: `njrat`
- USES -> tool: `redalpha`
- USES -> tool: `a-vulnerability-in-ms-office`
- RELATED_TO -> operation: `date-2017-activity-redalpha-new-campaigns-discovered-targeting-the-tibetan-communit-b04e36619880`
- RELATED_TO -> operation: `date-2021-activity-redalpha-conducts-multi-year-credential-theft-campaign-targeting-640c5f642b16`
- TARGETS -> sector: `government`
- TARGETS -> sector: `the-tibetan-and-uyghur-communities-and-falun-gong-supporters`
- OPERATES_IN -> country: `china`

