# Sphinx

## Aliases
- APT-C-15

## Description
(Qihoo 360) Operation Sphinx is a cyber-espionage activity in the Middle East. The main victims are political and military organizations in Egypt, Israel and possibly other countries.  Sensitive data theft is what the attackers plotted for during the period from June, 2014 to November, 2015 when the activity was in its prime. We encountered some timestamps of the samples to be as early as December, 2011 which suggests the attack might be started much earlier, though further sound proof is needed. The main approach of Sphinx is watering hole attack on social web sites. Until now, we have obtained 314 pieces of sample malicious codes and 7 C2 domains.

## Motivation
- Information theft and espionage

## Known Tools
- [njRAT](../tools/njrat.md) (used by 22 threat actors)
- [Havex RAT](../tools/havex-rat.md) (used by 2 threat actors)
- [AnubisSpy](../tools/anubisspy.md) (used by 1 threat actors)
- [ROCK](../tools/rock.md) (used by 1 threat actors)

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
- **[Havex RAT](../tools/havex-rat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
- **[AnubisSpy](../tools/anubisspy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[ROCK](../tools/rock.md)**: used by **1** threat actors.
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
- https://docplayer.net/83717233-Sphinx-apt-c-15-targeted-cyber-attack-in-the-middle-east-table-of-contents.html
- https://blog.trendmicro.com/trendlabs-security-intelligence/cyberespionage-campaign-sphinx-goes-mobile-anubisspy/

## Graph Relationships
- USES -> tool: `anubisspy`
- USES -> tool: `havex-rat`
- USES -> tool: `njrat`
- USES -> tool: `rock`
- OPERATES_IN -> country: `unknown`

