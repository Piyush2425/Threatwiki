# Clever Kitten

## Aliases
- Group 41

## Description
(CrowdStrike) Clever Kitten primarily targets global companies with strategic importance to countries that are contrary to Iranian interests.

Clever Kitten actors have a strong affinity for PHP server-side attacks to make access; this is relatively unique amongst targeted attackers who often favor targeting a specific individual at a specific organization using social engineering. Some attackers have moved to leveraging strategic web compromises. The reason for this is likely the availability of exploits against web browsers, which for a variety of reasons allows an attacker to bypass security features such as Data Execution Prevention (DEP) or Address Space Layout Randomization (ASLR).

## Motivation
- Information theft and espionage

## Known Tools
- [Acunetix Web Vulnerability Scanner](../tools/acunetix-web-vulnerability-scanner.md) (used by 1 threat actors)
- [RC SHELL](../tools/rc-shell.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Acunetix Web Vulnerability Scanner](../tools/acunetix-web-vulnerability-scanner.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[RC SHELL](../tools/rc-shell.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Iran

## Sectors
- Global companies with strategic importance to countries that are contrary to Iranian interests.

## References
- https://www.crowdstrike.com/blog/whois-clever-kitten/

## Graph Relationships
- USES -> tool: `acunetix-web-vulnerability-scanner`
- USES -> tool: `rc-shell`
- TARGETS -> sector: `global-companies-with-strategic-importance-to-countries-that-are-contrary-to-iranian-interests`
- OPERATES_IN -> country: `iran`

