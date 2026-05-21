# Slingshot

## Aliases
- None

## Description
(Kaspersky) While  nalyzing an incident which involved a suspected keylogger, we identified a malicious library able to interact with a virtual file system, which is usually the sign of an advanced APT actor. This turned out to be a malicious loader internally named ‘Slingshot’, part of a new, and highly sophisticated attack platform that rivals Project Sauron and Regin in complexity.

While for most victims the infection vector for Slingshot remains unknown, we were able to find several cases where the attackers got access to MikroTik routers and placed a component downloaded by Winbox Loader, a management suite for MikroTik routers. In turn, this infected the administrator of the router.

We believe this cluster of activity started in at least 2012 and was still active at the time of this analysis (February 2018).

## Motivation
- Information theft and espionage

## Known Tools
- [Cahnadr](../tools/cahnadr.md) (used by 1 threat actors)
- [GollumApp](../tools/gollumapp.md) (used by 1 threat actors)
- [Slingshot](../tools/slingshot.md) (used by 1 threat actors)
- [winbox-a-utility-used-for-mikrotik-router-configuration](../tools/winbox-a-utility-used-for-mikrotik-router-configuration.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Cahnadr](../tools/cahnadr.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[GollumApp](../tools/gollumapp.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Slingshot](../tools/slingshot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[winbox-a-utility-used-for-mikrotik-router-configuration](../tools/winbox-a-utility-used-for-mikrotik-router-configuration.md)**: used by **1** threat actors.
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
- https://securelist.com/apt-slingshot/84312/

## Graph Relationships
- USES -> tool: `cahnadr`
- USES -> tool: `gollumapp`
- USES -> tool: `slingshot`
- USES -> tool: `winbox-a-utility-used-for-mikrotik-router-configuration`
- OPERATES_IN -> country: `unknown`

