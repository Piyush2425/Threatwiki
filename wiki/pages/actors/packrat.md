# Packrat

## Aliases
- None

## Description
(Citizen Lab) This report describes an extensive malware, phishing, and disinformation campaign active in several Latin American countries, including Ecuador, Argentina, Venezuela, and Brazil. The nature and geographic spread of the targets seems to point to a sponsor, or sponsors, with regional, political interests. The attackers, whom we have named Packrat, have shown a keen and systematic interest in the political opposition and the independent press in so-called ALBA countries (Bolivarian Alternative for the Americas), and their recently allied regimes. These countries are linked by a trade agreement as well as a cooperation on a range of non-financial matters.

After observing a wave of attacks in Ecuador in 2015, we linked these attacks to a campaign active in Argentina in 2014. The targeting in Argentina was discovered when the attackers attempted to compromise the devices of Alberto Nisman and Jorge Lanata. Building on what we had learned about these two campaigns, we then traced the group’s activities back as far as 2008.

This report brings together many of the pieces of this campaign, from malware and phishing, to command and control infrastructure spread across Latin America. It also highlights fake online organizations that Packrat has created in Venezuela and Ecuador. Who is responsible? We assess several scenarios, and consider the most likely to be that Packrat is sponsored by a state actor or actors, given their apparent lack of concern about discovery, their targets, and their persistence. However, we do not conclusively attribute Packrat to a particular sponsor.

## Motivation
- Information theft and espionage

## Known Tools
- [XtremeRAT](../tools/xtremerat.md) (used by 3 threat actors)
- [Adwind](../tools/adwind.md) (used by 2 threat actors)
- [CyberGate RAT](../tools/cybergate-rat.md) (used by 2 threat actors)
- [Adzok](../tools/adzok.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[XtremeRAT](../tools/xtremerat.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Molerats, Extreme Jackal, Gaza Cybergang](../actors/molerats-extreme-jackal-gaza-cybergang.md)
  - [TA558](../actors/ta558.md)
- **[Adwind](../tools/adwind.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [LazyScripter](../actors/lazyscripter.md)
- **[CyberGate RAT](../tools/cybergate-rat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Operation Layover](../actors/operation-layover.md)
- **[Adzok](../tools/adzok.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- [Latin America]

## Sectors
- Government
- Media
- high profile political figures, journalists, and others

## References
- https://citizenlab.ca/2015/12/packrat-report/

## Graph Relationships
- USES -> tool: `adwind`
- USES -> tool: `adzok`
- USES -> tool: `cybergate-rat`
- USES -> tool: `xtremerat`
- TARGETS -> sector: `government`
- TARGETS -> sector: `media`
- TARGETS -> sector: `high-profile-political-figures-journalists-and-others`
- OPERATES_IN -> country: `latin-america`

