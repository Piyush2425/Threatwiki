# Earth Lamia

## Aliases
- None

## Description
(Trend Micro) Trend Research has identified Earth Lamia as an APT threat actor that exploits vulnerabilities in web applications to gain access to organizations, using various techniques for data exfiltration.

Earth Lamia develops and customizes hacking tools to evade detection, such as PULSEPACK and BypassBoss.

Earth Lamia has primarily targeted organizations in Brazil, India, and Southeast Asia since 2023. Initially focused on financial services, the group shifted to logistics and online retail, most recently focusing on IT companies, universities, and government organizations.

## Motivation
- Information theft and espionage

## Known Tools
- [BypassBoss](../tools/bypassboss.md) (used by 1 threat actors)
- [PULSEPACK](../tools/pulsepack.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[BypassBoss](../tools/bypassboss.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[PULSEPACK](../tools/pulsepack.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- China

## Sectors
- Education
- Financial
- Government
- IT
- Retail
- Shipping and Logistics

## References
- https://www.trendmicro.com/en_us/research/25/e/earth-lamia.html

## Graph Relationships
- USES -> tool: `bypassboss`
- USES -> tool: `pulsepack`
- TARGETS -> sector: `education`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `it`
- TARGETS -> sector: `retail`
- TARGETS -> sector: `shipping-and-logistics`
- OPERATES_IN -> country: `china`

