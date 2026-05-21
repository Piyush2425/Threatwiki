# Achilles

## Aliases
- None

## Description
This actor may be related to {{Iridium}}.

(AdvIntel) “Achilles” is an English-speaking threat actor primarily operating on various English-language underground hacking forums as well as through secure messengers. Achilles specializes in obtaining accesses to high-value corporate internal networks.

On May 4, 2019, Achilles claimed to have access to UNICEF network as well as networks of several high-profile corporate entities. They were able to provide evidence of their presence within the UNICEF network and two private sector companies. It is noteworthy that they provided access to networks at a relatively low price range of $5,000 USD to $2,000 USD.

The majority of Achilles offers are related to breaches into multinational corporate networks via external VPN and compromised RDPs. Targets include private companies and government organizations, primarily in the British Commonwealth. Achilles has been particularly active on forums through the last seven months, with rising spikes in activities in Fall 2018 and Spring 2019.

## Motivation
- Financial crime

## Known Tools
- [RDP](../tools/rdp.md) (used by 3 threat actors)

## Threat Actor Interconnection Index
- **[RDP](../tools/rdp.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Fxmsp](../actors/fxmsp.md)
  - [Sweed](../actors/sweed.md)

## Related Groups
- None

## Operations
- {'date': '2018-10', 'activity': 'Breach of Navy shipbuilder Austal\nhttps://www.abc.net.au/news/2018-11-13/iranian-hackers-suspected-in-austal-cyber-breach/10489310'}

## Countries
- [Unknown]

## Sectors
- Defense
- Government
- private sectors

## References
- https://www.advanced-intel.com/blog/achilles-hacker-behind-attacks-on-military-shipbuilders-unicef-international-corporations
- https://www.bleepingcomputer.com/news/security/another-hacker-selling-access-to-charity-antivirus-firm-networks/

## Graph Relationships
- USES -> tool: `rdp`
- RELATED_TO -> operation: `date-2018-10-activity-breach-of-navy-shipbuilder-austal-nhttps-www-abc-net-au-news-d9e3f4dd647d`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- TARGETS -> sector: `private-sectors`
- OPERATES_IN -> country: `unknown`

