# Operation Ghostwriter

## Aliases
- UNC1151
- TA445
- UAC-0051
- UAC-0057
- PUSHCHA
- DEV-0257
- Storm-0257
- White Lynx

## Description
(FireEye) Mandiant Threat Intelligence has tied together several information operations that we assess with moderate confidence comprise part of a broader influence campaign—ongoing since at least March 2017—aligned with Russian security interests. The operations have primarily targeted audiences in Lithuania, Latvia, and Poland with narratives critical of the North Atlantic Treaty Organization’s (NATO) presence in Eastern Europe, occasionally leveraging other themes such as anti-U.S. and COVID-19-related narratives as part of this broader anti-NATO agenda. We have dubbed this campaign “Ghostwriter.”

Many, though not all of the incidents we suspect to be part of the Ghostwriter campaign, appear to have leveraged website compromises or spoofed email accounts to disseminate fabricated content, including falsified news articles, quotes, correspondence and other documents designed to appear as coming from military officials and political figures in the target countries.

## Motivation
- Information theft and espionage
- Sabotage and destruction

## Known Tools
- [Cobalt Strike](../tools/cobalt-strike.md) (used by 67 threat actors)
- [Impacket](../tools/impacket.md) (used by 17 threat actors)
- [HALFSHELL](../tools/halfshell.md) (used by 1 threat actors)
- [RADIOSTAR](../tools/radiostar.md) (used by 1 threat actors)
- [VIDEOKILLER](../tools/videokiller.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Cobalt Strike](../tools/cobalt-strike.md)**: used by **67** threat actors.
  Other groups using this tool:
  - [ALTDOS, Desorden](../actors/altdos-desorden.md)
  - [APT 19, Deep Panda, C0d0so0](../actors/apt-19-deep-panda-c0d0so0.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Barium](../actors/barium.md)
  - [Bronze Highland](../actors/bronze-highland.md)
  - +58 more groups
- **[Impacket](../tools/impacket.md)**: used by **17** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [Cadet Blizzard](../actors/cadet-blizzard.md)
  - [DEV-0270, Nemesis Kitten](../actors/dev-0270-nemesis-kitten.md)
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
  - [LightBasin](../actors/lightbasin.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Operation Harvest](../actors/operation-harvest.md)
  - +8 more groups
- **[HALFSHELL](../tools/halfshell.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[RADIOSTAR](../tools/radiostar.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[VIDEOKILLER](../tools/videokiller.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2021', 'activity': 'Ghostwriter Update: Cyber Espionage Group UNC1151 Likely Conducts Ghostwriter Influence Activity\nhttps://content.fireeye.com/web-assets/rpt-unc1151-ghostwriter-update'}
- {'date': '2021-03', 'activity': 'German Parliament targeted again by Russian state hackers\nhttps://www.bleepingcomputer.com/news/security/german-parliament-targeted-again-by-russian-state-hackers/'}
- {'date': '2022-01', 'activity': 'Ukraine suspects group linked to Belarus intelligence over cyberattack\nhttps://www.reuters.com/world/europe/exclusive-ukraine-suspects-group-linked-belarus-intelligence-over-cyberattack-2022-01-15/'}
- {'date': '2022-02', 'activity': 'Ukraine links Belarusian hackers to phishing targeting its military\nhttps://www.bleepingcomputer.com/news/security/ukraine-links-belarusian-hackers-to-phishing-targeting-its-military/'}
- {'date': '2022-02', 'activity': 'In the past several days, we’ve seen increased targeting of people in Ukraine, including Ukrainian military and public figures\nhttps://about.fb.com/news/2022/02/security-updates-ukraine/'}
- {'date': '2022-02', 'activity': 'Operation “Asylum Ambuscade”\nState Actor Uses Compromised Private Ukrainian Military Emails to Target European Governments and Refugee Movement\nhttps://www.proofpoint.com/us/blog/threat-insight/asylum-ambuscade-state-actor-uses-compromised-private-ukrainian-military-emails\nhttps://www.welivesecurity.com/2023/06/08/asylum-ambuscade-crimeware-or-cyberespionage/'}
- {'date': '2022-02', 'activity': 'Ghostwriter/UNC1151, a Belarusian threat actor, has conducted credential phishing campaigns over the past week against Polish and Ukrainian government and military organizations.\nhttps://blog.google/threat-analysis-group/update-threat-landscape-ukraine/'}
- {'date': '2022-03', 'activity': 'GhostWriter APT targets state entities of Ukraine with Cobalt Strike Beacon\nhttps://securityaffairs.co/wordpress/129527/apt/ghostwriter-apt-targets-state-entities-of-ukraine-with-cobalt-strike-beacon.html'}
- {'date': '2022-03', 'activity': "Ghostwriter, a Belarusian threat actor, recently introduced a new capability into their credential phishing campaigns. In mid-March, a security researcher released a blog post detailing a 'Browser in the Browser' phishing technique.\nhttps://blog.google/threat-analysis-group/tracking-cyber-activity-eastern-europe/"}
- {'date': '2022-04', 'activity': 'Ghostwriter, a Belarusian threat actor, has remained active during the course of the war and recently resumed targeting of Gmail accounts via credential phishing.\nhttps://blog.google/threat-analysis-group/update-on-cyber-activity-in-eastern-europe/'}
- {'date': '2022-04', 'activity': 'Malicious campaigns target government, military and civilian entities in Ukraine, Poland\nhttps://blog.talosintelligence.com/malicious-campaigns-target-entities-in-ukraine-poland/'}
- {'date': '2024-04', 'activity': 'UNC1151 Strikes Again: Unveiling Their Tactics Against Ukraine’s Ministry of Defence\nhttps://cyble.com/blog/unc1151-strikes-again-unveiling-their-tactics-against-ukraines-ministry-of-defence/'}
- {'date': '2025-01', 'activity': 'Ghostwriter | New Campaign Targets Ukrainian Government and Belarusian Opposition\nhttps://www.sentinelone.com/labs/ghostwriter-new-campaign-targets-ukrainian-government-and-belarusian-opposition/'}

## Countries
- Belarus

## Sectors
- Defense
- Education
- Government
- Media

## References
- https://www.fireeye.com/content/dam/fireeye-www/blog/pdfs/Ghostwriter-Influence-Campaign.pdf
- https://www.prevailion.com/diving-deep-into-unc1151s-infrastructure-ghostwriter-and-beyond/
- https://www.mandiant.com/resources/unc1151-linked-to-belarus-government
- https://services.google.com/fh/files/blogs/google_fog_of_war_research_report.pdf
- https://blog.google/threat-analysis-group/ukraine-remains-russias-biggest-cyber-focus-in-2023/

## Graph Relationships
- USES -> tool: `cobalt-strike`
- USES -> tool: `halfshell`
- USES -> tool: `impacket`
- USES -> tool: `radiostar`
- USES -> tool: `videokiller`
- RELATED_TO -> operation: `date-2021-activity-ghostwriter-update-cyber-espionage-group-unc1151-likely-conducts-dd1eda218b68`
- RELATED_TO -> operation: `date-2021-03-activity-german-parliament-targeted-again-by-russian-state-hackers-nht-3dae8b465763`
- RELATED_TO -> operation: `date-2022-01-activity-ukraine-suspects-group-linked-to-belarus-intelligence-over-cy-af728cf001ff`
- RELATED_TO -> operation: `date-2022-02-activity-ukraine-links-belarusian-hackers-to-phishing-targeting-its-mi-705d75b81086`
- RELATED_TO -> operation: `date-2022-02-activity-in-the-past-several-days-we-ve-seen-increased-targeting-of-pe-8bf718373bc2`
- RELATED_TO -> operation: `date-2022-02-activity-operation-asylum-ambuscade-nstate-actor-uses-compromised-priv-f27e84ceec53`
- RELATED_TO -> operation: `date-2022-02-activity-ghostwriter-unc1151-a-belarusian-threat-actor-has-conducted-c-1e24e9b25299`
- RELATED_TO -> operation: `date-2022-03-activity-ghostwriter-apt-targets-state-entities-of-ukraine-with-cobalt-84d8249e2ee3`
- RELATED_TO -> operation: `date-2022-03-activity-ghostwriter-a-belarusian-threat-actor-recently-introduced-a-n-a06af23fea01`
- RELATED_TO -> operation: `date-2022-04-activity-ghostwriter-a-belarusian-threat-actor-has-remained-active-dur-fb4e610a09ed`
- RELATED_TO -> operation: `date-2022-04-activity-malicious-campaigns-target-government-military-and-civilian-e-b43c40f25a3b`
- RELATED_TO -> operation: `date-2024-04-activity-unc1151-strikes-again-unveiling-their-tactics-against-ukraine-72ffa066b103`
- RELATED_TO -> operation: `date-2025-01-activity-ghostwriter-new-campaign-targets-ukrainian-government-and-bel-60caa079d3bc`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- TARGETS -> sector: `media`
- OPERATES_IN -> country: `belarus`

