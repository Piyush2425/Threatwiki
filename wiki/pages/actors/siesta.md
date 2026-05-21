# Siesta

## Aliases
- None

## Description
(Trend Micro) In the past few weeks, we have received several reports of targeted attacks that exploited various application vulnerabilities to infiltrate various organizations. Similar to the {{Safe}} Campaign, the campaigns we noted went seemingly unnoticed and under the radar.

(FireEye) FireEye recently looked deeper into the activity discussed in TrendMicro’s blog and dubbed the “Siesta” campaign. The tools, modus operandi, and infrastructure used in the campaign present two possibilities: either the Chinese cyber-espionage unit {{Comment Crew, APT 1}} is perpetrating this activity, or another group is using the same tactics and tools as the legacy APT1.

The Siesta campaign reinforces the fact that analysts and network defenders should remain on the lookout for known, public indicators and for shared attributes that allow security experts to detect multiple actors with one signature.

## Motivation
- Information theft and espionage

## Known Tools
- [Poison Ivy](../tools/poison-ivy.md) (used by 25 threat actors)

## Threat Actor Interconnection Index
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

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Defense
- Energy
- Financial
- Government
- Healthcare
- Media
- Telecommunications
- Transportation

## References
- https://blog.trendmicro.com/trendlabs-security-intelligence/the-siesta-campaign-a-new-targeted-attack-awakens/
- https://www.fireeye.com/blog/threat-research/2014/03/a-detailed-examination-of-the-siesta-campaign.html

## Graph Relationships
- USES -> tool: `poison-ivy`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `media`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `transportation`
- OPERATES_IN -> country: `china`

