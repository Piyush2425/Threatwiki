# Tortilla

## Aliases
- None

## Description
(Talos) Cisco Talos recently discovered a malicious campaign deploying variants of the Babuk ransomware predominantly affecting users in the U.S. with smaller number of infections in U.K., Germany, Ukraine, Finland, Brazil, Honduras and Thailand.

The actor of the campaign is sometimes referred to as Tortilla, based on the payload file names used in the campaign. This is a new actor operating since July 2021. Prior to this ransomware, Tortilla has been experimenting with other payloads, such as the PowerShell-based netcat clone Powercat, which is known to provide attackers with unauthorized access to Windows machines.

We assess with moderate confidence that the initial infection vector is exploitation of ProxyShell vulnerabilities in Microsoft Exchange Server through the deployment of China Chopper web shell.

## Motivation
- Financial gain

## Known Tools
- [China Chopper](../tools/china-chopper.md) (used by 20 threat actors)
- [Babuk Locker](../tools/babuk-locker.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[China Chopper](../tools/china-chopper.md)**: used by **20** threat actors.
  Other groups using this tool:
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [Dalbit](../actors/dalbit.md)
  - [DragonSpark](../actors/dragonspark.md)
  - [Emissary Panda, APT 27, LuckyMouse, Bronze Union](../actors/emissary-panda-apt-27-luckymouse-bronze-union.md)
  - [Flax Typhoon](../actors/flax-typhoon.md)
  - [Gallium](../actors/gallium.md)
  - [Gelsemium](../actors/gelsemium.md)
  - +11 more groups
- **[Babuk Locker](../tools/babuk-locker.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Indrik Spider](../actors/indrik-spider.md)

## Related Groups
- None

## Operations
- None

## Countries
- [Unknown]

## Sectors
- None

## References
- https://blog.talosintelligence.com/2021/11/babuk-exploits-exchange.html

## Graph Relationships
- USES -> tool: `babuk-locker`
- USES -> tool: `china-chopper`
- OPERATES_IN -> country: `unknown`

