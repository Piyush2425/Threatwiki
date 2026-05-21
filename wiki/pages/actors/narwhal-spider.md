# Narwhal Spider

## Aliases
- Gold Essex
- Storm-0302

## Description
(CrowdStrike) CrowdStrike Falcon Intelligence has observed a new Cutwail spam campaign from NARWHAL SPIDER on 24 October 2018. NARWHAL SPIDER is the adversary name designated by Falcon Intelligence for the criminal operator of Cutwail version 2. NARWHAL SPIDER primarily provides spam services with a large customer base that has included malware operators such as {{Wizard Spider, Gold Blackburn}} (developer of TrickBot), affiliates of BAMBOO SPIDER (developer of Panda Zeus), and many others including URLZone, Nymaim and Gozi ISFB. The targets and payloads delivered through Cutwail spam campaigns are determined by the customers of NARWHAL SPIDER.

Cutwail has been observed to distribute Dyre (Wizard Spider, Gold Blackburn), Zeus Panda ({{Bamboo Spider, TA544}}) and much of the malware from {{TA505, Graceful Spider, Gold Evergreen}}.

## Motivation
- Financial gain

## Known Tools
- [Cutwail](../tools/cutwail.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Cutwail](../tools/cutwail.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2011-08', 'activity': 'Cutwail botnet resurfaces in major Facebook scam-paign\nhttps://www.infosecurity-magazine.com/news/cutwail-botnet-resurfaces-in-major-facebook-scam/'}
- {'date': '2013-10', 'activity': 'Without the Blackhole exploit kit around to inject malware such as the Zeus Trojan, keepers of the Cutwail spam bot have been forced to resort to some old-school methods of sending malware such as direct email attachments.\nhttps://threatpost.com/cutwail-botnet-feeling-effects-of-blackhole-takedown/103228/\nhttps://www.secureworks.com/blog/cutwail-spam-swapping-blackhole-for-magnitude-exploit-kit'}
- {'date': '2018-10', 'activity': 'The Japanese-language spam campaign uses a mixture of malicious PowerShell (PS) and steganography — a method of sending data in a concealed format — to distribute the eCrime malware family URLZone (a.k.a. Bebloh).\nhttps://www.crowdstrike.com/blog/cutwail-spam-campaign-uses-steganography-to-distribute-urlzone/'}

## Countries
- [Unknown]

## Sectors
- None

## References
- https://blog.malwaremustdie.org/2013/05/a-story-of-spambot-trojan-via-fake.html
- https://blog.avast.com/2013/06/25/15507/
- https://en.wikipedia.org/wiki/Cutwail_botnet

## Graph Relationships
- USES -> tool: `cutwail`
- RELATED_TO -> operation: `date-2011-08-activity-cutwail-botnet-resurfaces-in-major-facebook-scam-paign-nhttps-4b4c6599ffaa`
- RELATED_TO -> operation: `date-2013-10-activity-without-the-blackhole-exploit-kit-around-to-inject-malware-su-15243584d914`
- RELATED_TO -> operation: `date-2018-10-activity-the-japanese-language-spam-campaign-uses-a-mixture-of-malicio-b2fe850cef31`
- OPERATES_IN -> country: `unknown`

