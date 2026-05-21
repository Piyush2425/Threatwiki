# Sweed

## Aliases
- None

## Description
(Talos) Cisco Talos recently identified a large number of ongoing malware distribution campaigns linked to a threat actor we’re calling “SWEED,” including such notable malware as Formbook, Lokibot and Agent Tesla. Based on our research, SWEED — which has been operating since at least 2017 — primarily targets their victims with stealers and remote access trojans.

SWEED remains consistent across most of their campaigns in their use of spear-phishing emails with malicious attachments. While these campaigns have featured a myriad of different types of malicious documents, the actor primarily tries to infect its victims with a packed version of Agent Tesla — an information stealer that’s been around since at least 2014. The version of Agent Tesla that SWEED is using differs slightly from what we’ve seen in the past in the way that it is packed, as well as how it infects the system. In this post, we’ll run down each campaign we’re able to connect to SWEED, and talk about some of the actor’s tactics, techniques and procedures (TTPs).

## Motivation
- Information theft and espionage

## Known Tools
- [Agent Tesla](../tools/agent-tesla.md) (used by 7 threat actors)
- [LokiBot](../tools/lokibot.md) (used by 5 threat actors)
- [Formbook](../tools/formbook.md) (used by 4 threat actors)
- [RDP](../tools/rdp.md) (used by 3 threat actors)

## Threat Actor Interconnection Index
- **[Agent Tesla](../tools/agent-tesla.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [Aggah](../actors/aggah.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [OPERA1ER](../actors/opera1er.md)
  - [Operation Epic Manchego](../actors/operation-epic-manchego.md)
  - [RATicate](../actors/raticate.md)
  - [TA2541](../actors/ta2541.md)
- **[LokiBot](../tools/lokibot.md)**: used by **5** threat actors.
  Other groups using this tool:
  - [El Machete](../actors/el-machete.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Patchwork, Dropping Elephant](../actors/patchwork-dropping-elephant.md)
  - [RATicate](../actors/raticate.md)
- **[Formbook](../tools/formbook.md)**: used by **4** threat actors.
  Other groups using this tool:
  - [Cobalt Group](../actors/cobalt-group.md)
  - [Operation Epic Manchego](../actors/operation-epic-manchego.md)
  - [RATicate](../actors/raticate.md)
- **[RDP](../tools/rdp.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Achilles](../actors/achilles.md)
  - [Fxmsp](../actors/fxmsp.md)

## Related Groups
- None

## Operations
- {'date': '2017', 'activity': 'Steganography\nOne of the earliest SWEED campaigns Talos identified dates back to 2017. In this attack, the actors placed droppers inside of ZIP archives, and then attached those ZIPs to emails. The attachments usually had file names similar to “Java_Updater.zip” or “P-O of Jun2017.zip”.'}
- {'date': '2018-01', 'activity': 'In early 2018, we observed that SWEED began leveraging Java-based droppers. Similar to previous campaigns, the JAR was directly attached to emails and used file names such as “Order_2018.jar”. The purpose of the JAR was to obtain information about the infected system and facilitate the download of a packed version of Agent Tesla.'}
- {'date': '2018-04', 'activity': 'In April 2018, SWEED began making use of a previously disclosed Office exploit. One of the documents featured in these email campaigns was notable because it was a PowerPoint document (PPXS). Code contained inside one of the slides triggers an exploit for CVE-2017-8759, a remote code execution vulnerability in Microsoft .NET framework.'}
- {'date': '2018-05', 'activity': 'In May 2018, campaigns being conducted by SWEED began leveraging another vulnerability in Microsoft Office: CVE-2017-11882, a remote code execution bug in Microsoft Office that is commonly observed being leveraged in malicious documents used in commodity malware distribution.'}
- {'date': '2019', 'activity': 'Beginning in 2019, the campaigns associated with SWEED began leveraging malicious Office macros. As with previous attacks, they are leveraging spear-phishing emails and malicious attachments to initiate the infection process.\nhttps://blog.talosintelligence.com/2019/07/sweed-agent-tesla.html'}

## Countries
- [Unknown]

## Sectors
- Defense
- Energy
- Financial
- Shipping and Logistics
- Manufacturing
- Human Resources

## References
- https://blog.talosintelligence.com/2019/07/sweed-agent-tesla.html

## Graph Relationships
- USES -> tool: `agent-tesla`
- USES -> tool: `formbook`
- USES -> tool: `lokibot`
- USES -> tool: `rdp`
- RELATED_TO -> operation: `date-2017-activity-steganography-none-of-the-earliest-sweed-campaigns-talos-identif-b9bf0e3bdebe`
- RELATED_TO -> operation: `date-2018-01-activity-in-early-2018-we-observed-that-sweed-began-leveraging-java-ba-1b54ab33a58b`
- RELATED_TO -> operation: `date-2018-04-activity-in-april-2018-sweed-began-making-use-of-a-previously-disclose-1496556775ef`
- RELATED_TO -> operation: `date-2018-05-activity-in-may-2018-campaigns-being-conducted-by-sweed-began-leveragi-d883fd4a3a4b`
- RELATED_TO -> operation: `date-2019-activity-beginning-in-2019-the-campaigns-associated-with-sweed-began-leve-dbceaf92c784`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `shipping-and-logistics`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `human-resources`
- OPERATES_IN -> country: `unknown`

