# Rocket Kitten, Newscaster, NewsBeef

## Aliases
- Rocket Kitten
- Newscaster
- NewsBeef
- Group 83
- Parastoo

## Description
(Kaspersky) Newsbeef/Newscaster will find a way to compromise a web site, usually the vulnerability appears to be CMS related, in an outdated WordPress plugin, Joomla version, or Drupal version. Attackers usually perform one of two things, Newsbeef has been performing the first of the two:

- inject a src or iframe link into web pages or css sheets
- inject the content of an entire BeEF web page into one of the internally linked javascript helpers

The injected link will redirect visitors’ browsers to a BeEF server. Usually, the attackers deliver some of the tracking and system/browser identification and evercookie capabilities. Sometimes, it appears that they deliver the metasploit integration to exploit and deliver backdoors (we haven’t identified that exploitation activity in our ksn data related to this group just yet). Sometimes, it is used to pop up spoofed login input fields to steal social networking site credentials. We also haven’t detected that in ksn, but some partners have privately reported it about various incidents. But we have identified that attackers will redirect specific targets to laced Adobe Flash and other installers from websites that they operate.

So, the watering hole activity isn’t always and usually isn’t delivering backdoors. Most of the time, the watering hole injections are used to identify and track visitors or steal their browser history. Then, they deliver the backdoors to the right targets.

There is some infrastructure overlap with {{Magic Hound, APT 35, Cobalt Illusion, Charming Kitten}} and {{ITG18}}.

## Motivation
- Information theft and espionage

## Known Tools
- [FireMalv](../tools/firemalv.md) (used by 2 threat actors)
- [BeEF](../tools/beef.md) (used by 1 threat actors)
- [Ghole](../tools/ghole.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[FireMalv](../tools/firemalv.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
- **[BeEF](../tools/beef.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Ghole](../tools/ghole.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2011', 'activity': 'Operation “Newscaster”\nThe research firm iSight dubbed the operation Newscaster and said hackers used social-media sites like Twitter, Facebook and LinkedIn to draw their targets and then lure them to check out a bogus news site, NewsOnAir.org, filled with foreign policy and defense articles, The Post reported.\nThe overall aim is that the social-media platform would give the hackers connections with those at the top of public policy — and position them to tap into that information network.\nhttps://www.washingtontimes.com/news/2014/may/29/iranian-hackers-sucker-punch-us-defense-heads-crea/'}
- {'date': '2015-02', 'activity': 'Operation “Woolen-GoldFish”\nhttps://www.trendmicro.com/vinfo/us/security/news/cyber-attacks/operation-woolen-goldfish-when-kittens-go-phishing'}
- {'date': '2016-02', 'activity': 'In late February 2016, a University website in Iran stood out for thoroughly vetting its current and potential students and staff. The University’s web site served repackaged content from the Browser Exploitation Framework (BeEF) with embedded JavaScript content.\nhttps://securelist.com/freezer-paper-around-free-meat/74503/'}
- {'date': '2017', 'activity': 'Fake news website BritishNews to infect visitors\nOn the same note, we identified a fake-news agency “established” by the attackers, called “The British news agency” or “Britishnews” (inspired by BBC). Its website domain is britishnews.com[.]co and two other domains, broadcastbritishnews[.] ommand britishnews[.]org redirected to it.'}
- {'date': '2017', 'activity': 'Blackmailing BBC reporter with ‘naked photo’ threats\nIranian agents blackmailed a BBC Persian journalist by threatening to publish revealing photos of her as part of a wider campaign against the British media outlet, staff at the broadcaster told Arab News.\nNew details emerged on Saturday about alleged harassment of BBC Persian reporters’ family members and loved ones at the hands of the Iranian security services.\nhttp://www.arabnews.com/node/1195681/media'}

## Countries
- Iran

## Sectors
- Construction
- Defense
- Education
- Embassies
- Entertainment
- Government
- Manufacturing
- Media

## References
- https://securelist.com/freezer-paper-around-free-meat/74503/
- https://blog.checkpoint.com/wp-content/uploads/2015/11/rocket-kitten-report.pdf
- https://www.trendmicro.de/cloud-content/us/pdfs/security-intelligence/white-papers/wp-the-spy-kittens-are-back.pdf

## Graph Relationships
- USES -> tool: `beef`
- USES -> tool: `firemalv`
- USES -> tool: `ghole`
- RELATED_TO -> operation: `date-2011-activity-operation-newscaster-nthe-research-firm-isight-dubbed-the-operat-6346b92c6064`
- RELATED_TO -> operation: `date-2015-02-activity-operation-woolen-goldfish-nhttps-www-trendmicro-com-vinfo-us-02e423bac6f9`
- RELATED_TO -> operation: `date-2016-02-activity-in-late-february-2016-a-university-website-in-iran-stood-out-d5f8cd117ca7`
- RELATED_TO -> operation: `date-2017-activity-fake-news-website-britishnews-to-infect-visitors-non-the-same-no-50de581f08f5`
- RELATED_TO -> operation: `date-2017-activity-blackmailing-bbc-reporter-with-naked-photo-threats-niranian-agen-8b04ea736a01`
- TARGETS -> sector: `construction`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `education`
- TARGETS -> sector: `embassies`
- TARGETS -> sector: `entertainment`
- TARGETS -> sector: `government`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `media`
- OPERATES_IN -> country: `iran`

