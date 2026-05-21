# Operation Electric Powder

## Aliases
- None

## Description
(ClearSky) From April 2016 until at least February 2017, attackers have been spreading malware via fake Facebook profiles and pages, breached websites, self-hosted and cloud based websites. Various artifacts indicate that the main target of this campaign is IEC – Israel Electric Company. These include domains, file names, Java package names, and Facebook activity. We dubbed this campaign “Operation Electric Powder“.

Israel Electric Company (also known as Israel Electric Corporation) “is the largest supplier of electrical power in Israel. The IEC builds, maintains, and operates power generation stations, sub-stations, as well as transmission and distribution networks. The company is the sole integrated electric utility in the State of Israel. It installed generating capacity represents about 75% of the total electricity production capacity in the country.”

It is notable that the operational level and the technological sophistication of the attackers are not high. Also, they are having hard time preparing decoy documents and websites in Hebrew and English. Therefore, in most cases a vigilant target should be able to notice the attack and avoid infection. We do not have indication that the attacks succeeded in infecting IEC related computers or stealing information.

Currently we do not know who is behind Operation Electric Powder or what its objectives are.

Also see {{WildCard}}.

This actor is reported as potentially linked to the threat actor known as {{Molerats, Extreme Jackal, Gaza Cybergang}}, but no strong evidence has been found.

## Motivation
- Information theft and espionage

## Known Tools
- [SysJoker](../tools/sysjoker.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[SysJoker](../tools/sysjoker.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [WildCard](../actors/wildcard.md)

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- Energy

## References
- https://www.clearskysec.com/iec/

## Graph Relationships
- USES -> tool: `sysjoker`
- TARGETS -> sector: `energy`
- OPERATES_IN -> country: `unknown`

