# Wild Neutron, Butterfly, Sphinx Moth

## Aliases
- Wild Neutron
- Butterfly
- Morpho
- Sphinx Moth
- The Postal Group

## Description
(Symantec) A corporate espionage group has compromised a string of major corporations over the past three years in order to steal confidential information and intellectual property. The gang, which Symantec calls Butterfly, is not-state sponsored, rather financially motivated. It has attacked multi-billion dollar companies operating in the internet, IT software, pharmaceutical, and commodities sectors. Twitter, Facebook, Apple, and Microsoft are among the companies who have publicly acknowledged attacks.

Butterfly is technically proficient and well resourced. The group has developed a suite of custom malware tools capable of attacking both Windows and Apple computers, and appears to have used at least one zero-day vulnerability in its attacks. It keeps a low profile and maintains good operational security. After successfully compromising a target organization, it cleans up after itself before moving on to its next target.

This group operates at a much higher level than the average cybercrime gang. It is not interested in stealing credit card details or customer databases and is instead focused on high-level corporate information. Butterfly may be selling this information to the highest bidder or may be operating as hackers for hire. Stolen information could also be used for insider-trading purposes.

## Motivation
- Information theft and espionage

## Known Tools
- [HesperBot](../tools/hesperbot.md) (used by 1 threat actors)
- [JripBot](../tools/jripbot.md) (used by 1 threat actors)
- [many-0-days-vulnerabilities](../tools/many-0-days-vulnerabilities.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[HesperBot](../tools/hesperbot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[JripBot](../tools/jripbot.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[many-0-days-vulnerabilities](../tools/many-0-days-vulnerabilities.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2013-01', 'activity': 'Attack on Twitter\nhttps://blog.twitter.com/official/en_us/a/2013/keeping-our-users-secure.html'}
- {'date': '2013-02', 'activity': 'Attack on Facebook\nhttps://www.facebook.com/notes/facebook-security/protecting-people-on-facebook/10151249208250766'}
- {'date': '2013-02', 'activity': 'Attack on Apple\nhttps://www.reuters.com/article/us-apple-hackers/exclusive-apple-macs-hit-by-hackers-who-targeted-facebook-idUSBRE91I10920130219'}
- {'date': '2013-02', 'activity': 'Attack on Microsoft\nhttps://blogs.technet.microsoft.com/msrc/2013/02/22/recent-cyberattacks/'}

## Countries
- [Unknown]

## Sectors
- Financial
- Healthcare
- IT
- Bitcoin-related companies, Investment companies, Real estate, lawyers and individual users

## References
- https://www.symantec.com/connect/blogs/butterfly-profiting-high-level-corporate-attacks
- https://securelist.com/wild-neutron-economic-espionage-threat-actor-returns-with-new-tricks/71275/
- https://research.kudelskisecurity.com/2015/11/05/sphinx-moth-expanding-our-knowledge-of-the-wild-neutron-morpho-apt/

## Graph Relationships
- USES -> tool: `hesperbot`
- USES -> tool: `jripbot`
- USES -> tool: `many-0-days-vulnerabilities`
- RELATED_TO -> operation: `date-2013-01-activity-attack-on-twitter-nhttps-blog-twitter-com-official-en-us-a-20-cb4404a9d08f`
- RELATED_TO -> operation: `date-2013-02-activity-attack-on-facebook-nhttps-www-facebook-com-notes-facebook-sec-42c5e24467fe`
- RELATED_TO -> operation: `date-2013-02-activity-attack-on-apple-nhttps-www-reuters-com-article-us-apple-hacke-aa397745539d`
- RELATED_TO -> operation: `date-2013-02-activity-attack-on-microsoft-nhttps-blogs-technet-microsoft-com-msrc-2-8475508c5586`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `it`
- TARGETS -> sector: `bitcoin-related-companies-investment-companies-real-estate-lawyers-and-individual-users`
- OPERATES_IN -> country: `unknown`

