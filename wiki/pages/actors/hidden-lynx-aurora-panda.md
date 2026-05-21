# Hidden Lynx, Aurora Panda

## Aliases
- Hidden Lynx
- Aurora Panda
- Group 8
- Heart Typhoon

## Description
(Symantec) The Hidden Lynx group has been in operation since at least 2009 and is most likely a professional organization that offers a “hackers for hire” service. They have the capability to attack many organizations with concurrently running campaigns. They operate efficiently and move quickly and methodically. Based on these factors, the Hidden Lynx group would need to be a sizeable organization made up of between 50 and 100 individuals.

Much of the attack infrastructure and tools used during these campaigns originate from network infrastructure in China. The Hidden Lynx group makes regular use of zero-day exploits and has the ability to rework and customize exploits quickly. They are methodical in their approach and they display a skillset far in advance of some other attack groups also operating in that region, such as the Comment Crew (also known as APT1). The Hidden Lynx group is an advanced persistent threat that has been in operation for at least four years and is breaking into some of the best-protected organizations in the world. With a zero-day attack already under their belt in 2013, they continue to operate at the leading edge of targeted attacks.

This group appears to be closely associated with {{APT 17, Deputy Dog, Elderwood, Sneaky Panda}}.

## Motivation
- Information theft and espionage

## Known Tools
- [BlackCoffee](../tools/blackcoffee.md) (used by 5 threat actors)
- [HiKit](../tools/hikit.md) (used by 4 threat actors)
- [Naid](../tools/naid.md) (used by 2 threat actors)
- [Moudoor](../tools/moudoor.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[BlackCoffee](../tools/blackcoffee.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 41](../actors/apt-41.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Leviathan, APT 40, TEMP.Periscope](../actors/leviathan-apt-40-temp-periscope.md)
- **[HiKit](../tools/hikit.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
- **[Naid](../tools/naid.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
- **[Moudoor](../tools/moudoor.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2012-06', 'activity': 'VOHO campaign\nThe VOHO campaign, first publicized by RSA, is one of the largest and most successful watering-hole attacks to date. The campaign combined both regional and industry-specific attacks and predominantly targeted organizations that operate in the United States. In a rapidly spreading two-phase attack, which started on June 25 and finished July 18, nearly 4,000 machines had downloaded a malicious payload. These payloads were being delivered to unsuspecting victims from legitimate websites that were strategically compromised.\nhttps://www.symantec.com/content/en/us/enterprise/media/security_response/whitepapers/hidden_lynx.pdf'}
- {'date': '2012-07', 'activity': 'Breach of the Bit9 website\nhttps://blog.bit9.com/2013/02/08/bit9-and-our-customers-security/'}

## Countries
- China

## Sectors
- Construction
- Defense
- Education
- Financial
- Food and Agriculture
- Engineering
- Healthcare
- IT
- Government
- Media
- Non-profit organizations
- Pharmaceutical
- Retail
- lawyers

## References
- https://www.symantec.com/content/en/us/enterprise/media/security_response/whitepapers/hidden_lynx.pdf
- https://www.symantec.com/connect/blogs/hidden-lynx-professional-hackers-hire
- https://www.recordedfuture.com/hidden-lynx-analysis/

## Graph Relationships
- USES -> tool: `blackcoffee`
- USES -> tool: `hikit`
- USES -> tool: `moudoor`
- USES -> tool: `naid`
- RELATED_TO -> operation: `date-2012-06-activity-voho-campaign-nthe-voho-campaign-first-publicized-by-rsa-is-o-6a0a6b26c839`
- RELATED_TO -> operation: `date-2012-07-activity-breach-of-the-bit9-website-nhttps-blog-bit9-com-2013-02-08-bi-1ed0d9b4c91d`
- TARGETS -> sector: `construction`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `education`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `food-and-agriculture`
- TARGETS -> sector: `engineering`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `it`
- TARGETS -> sector: `government`
- TARGETS -> sector: `media`
- TARGETS -> sector: `non-profit-organizations`
- TARGETS -> sector: `pharmaceutical`
- TARGETS -> sector: `retail`
- TARGETS -> sector: `lawyers`
- OPERATES_IN -> country: `china`

