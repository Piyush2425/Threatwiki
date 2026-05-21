# Confucius

## Aliases
- G0142

## Description
(Trend Micro) Confucius’ campaigns were reportedly active as early as 2013, abusing Yahoo! And Quora forums as part of their command-and-control (C&C) communications. We stumbled upon Confucius, likely from South Asia, while delving into Patchwork’s cyberespionage operations.

Confucius’ operations include deploying bespoke backdoors and stealing files from their victim’s systems with tailored file stealers. The stolen files are then exfiltrated by abusing a cloud service provider. Some of these file stealers specifically target files from USB devices, probably to overcome air-gapped environments.

This group seems to be associated with {{Patchwork, Dropping Elephant}}.

## Motivation
- Information theft and espionage

## Known Tools
- [ApacheStealer](../tools/apachestealer.md) (used by 1 threat actors)
- [Confucius](../tools/confucius.md) (used by 1 threat actors)
- [Hornbill](../tools/hornbill.md) (used by 1 threat actors)
- [MY24](../tools/my24.md) (used by 1 threat actors)
- [remote-access-c3](../tools/remote-access-c3.md) (used by 1 threat actors)
- [sctrls](../tools/sctrls.md) (used by 1 threat actors)
- [sip_telephone](../tools/sip-telephone.md) (used by 1 threat actors)
- [Sneepy](../tools/sneepy.md) (used by 1 threat actors)
- [SunBird](../tools/sunbird.md) (used by 1 threat actors)
- [swissknife2](../tools/swissknife2.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[ApacheStealer](../tools/apachestealer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Confucius](../tools/confucius.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Hornbill](../tools/hornbill.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MY24](../tools/my24.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[remote-access-c3](../tools/remote-access-c3.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[sctrls](../tools/sctrls.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[sip_telephone](../tools/sip-telephone.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Sneepy](../tools/sneepy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SunBird](../tools/sunbird.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[swissknife2](../tools/swissknife2.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2017-10', 'activity': 'In recent weeks, Unit 42 has discovered three documents crafted to exploit the InPage program. InPage is a word processor program that supports languages such as Urdu, Persian, Pashto, and Arabic. The three InPage exploit files are linked through their use of very similar shellcode, which suggests that either the same actor is behind these attacks, or the attackers have access to a shared builder.\nhttps://unit42.paloaltonetworks.com/unit42-recent-inpage-exploits-lead-multiple-malware-families/'}
- {'date': '2017 Late', 'activity': 'Probing Confucius’ infrastructure, we came across websites offering Windows and Android chat applications, most likely iterations of its predecessor, Simple Chat Point: Secret Chat Point, and Tweety Chat. We are admittedly uncertain of the extent — and success — of their use, but it’s one of the ingredients of the group’s operations.\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/deciphering-confucius-cyberespionage-operations/'}
- {'date': '2018-05', 'activity': 'During their previous campaign, we found Confucius using fake romance websites to entice victims into installing malicious Android applications. This time, the threat actor seems to have a new modus operandi, setting up two new websites and new payloads with which to compromise its targets.\nhttps://blog.trendmicro.com/trendlabs-security-intelligence/confucius-update-new-tools-and-techniques-further-connections-with-patchwork/'}
- {'date': '2021-08', 'activity': 'Confucius Uses Pegasus Spyware-related Lures to Target Pakistani Military\nhttps://www.trendmicro.com/en_us/research/21/h/confucius-uses-pegasus-spyware-related-lures-to-target-pakistani.html'}

## Countries
- India

## Sectors
- None

## References
- https://unit42.paloaltonetworks.com/unit42-confucius-says-malware-families-get-further-by-abusing-legitimate-websites/
- https://documents.trendmicro.com/assets/research-deciphering-confucius-cyberespionage-operations.pdf

## Graph Relationships
- USES -> tool: `apachestealer`
- USES -> tool: `confucius`
- USES -> tool: `hornbill`
- USES -> tool: `my24`
- USES -> tool: `sctrls`
- USES -> tool: `remote-access-c3`
- USES -> tool: `sip-telephone`
- USES -> tool: `sunbird`
- USES -> tool: `swissknife2`
- USES -> tool: `sneepy`
- RELATED_TO -> operation: `date-2017-10-activity-in-recent-weeks-unit-42-has-discovered-three-documents-crafte-ea7c5d9557d8`
- RELATED_TO -> operation: `date-2017-late-activity-probing-confucius-infrastructure-we-came-across-websites-of-2ccc3e56300d`
- RELATED_TO -> operation: `date-2018-05-activity-during-their-previous-campaign-we-found-confucius-using-fake-8f28be7e2bba`
- RELATED_TO -> operation: `date-2021-08-activity-confucius-uses-pegasus-spyware-related-lures-to-target-pakist-3337919f43b9`
- OPERATES_IN -> country: `india`

