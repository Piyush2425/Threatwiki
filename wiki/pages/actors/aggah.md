# Aggah

## Aliases
- None

## Description
(Palo Alto) In March 2019, Unit 42 began looking into an attack campaign that appeared to be primarily focused on organizations within a Middle Eastern country. Further analysis revealed that this activity is likely part of a much larger campaign impacting not only that region but also the United States, and throughout Europe and Asia.

Our analysis of the delivery document revealed it was built to load a malicious macro-enabled document from a remote server via Template Injection. These macros use BlogSpot posts to obtain a script that uses multiple Pastebin pastes to download additional scripts, which ultimately result in the final payload being RevengeRAT configured with a duckdns[.]org domain for C2. During our research, we found several related delivery documents that followed the same process to ultimately install RevengeRAT hosted on Pastebin, which suggests the actors used these TTPs throughout their attack campaign.

Initially, we believed this activity to be potentially associated with the {{Gorgon Group}}. Our hypothesis was based on the high level TTPs including the use of RevengeRAT. However, Unit 42 has not yet identified direct overlaps with other high-fidelity Gorgon Group indicators. Based on this, we are not able to assign this activity to the Gorgon group with an appropriate level of certainty.

In light of that, Unit 42 refers to the activity described in this blog as the Aggah Campaign based on the actor’s alias “hagga”, which was used to split data sent to the RevengeRAT C2 server and was the name of one of the Pastebin accounts used to host the RevengeRAT payloads.

## Motivation
- Information theft and espionage
- Financial gain

## Known Tools
- [njRAT](../tools/njrat.md) (used by 22 threat actors)
- [NanoCore RAT](../tools/nanocore-rat.md) (used by 8 threat actors)
- [Agent Tesla](../tools/agent-tesla.md) (used by 7 threat actors)
- [RevengeRAT](../tools/revengerat.md) (used by 6 threat actors)
- [Warzone RAT](../tools/warzone-rat.md) (used by 6 threat actors)
- [Aggah](../tools/aggah.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[njRAT](../tools/njrat.md)**: used by **22** threat actors.
  Other groups using this tool:
  - [APT 41](../actors/apt-41.md)
  - [Aquatic Panda](../actors/aquatic-panda.md)
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Goldmouse, APT-C-27](../actors/goldmouse-apt-c-27.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Group5](../actors/group5.md)
  - [LazyScripter](../actors/lazyscripter.md)
  - [Molerats, Extreme Jackal, Gaza Cybergang](../actors/molerats-extreme-jackal-gaza-cybergang.md)
  - +13 more groups
- **[NanoCore RAT](../tools/nanocore-rat.md)**: used by **8** threat actors.
  Other groups using this tool:
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Group5](../actors/group5.md)
  - [Operation Comando](../actors/operation-comando.md)
  - [RevengeHotels](../actors/revengehotels.md)
  - [TA2722](../actors/ta2722.md)
  - [Vendetta, TA2719](../actors/vendetta-ta2719.md)
- **[Agent Tesla](../tools/agent-tesla.md)**: used by **7** threat actors.
  Other groups using this tool:
  - [Gorgon Group](../actors/gorgon-group.md)
  - [OPERA1ER](../actors/opera1er.md)
  - [Operation Epic Manchego](../actors/operation-epic-manchego.md)
  - [RATicate](../actors/raticate.md)
  - [Sweed](../actors/sweed.md)
  - [TA2541](../actors/ta2541.md)
- **[RevengeRAT](../tools/revengerat.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [Gorgon Group](../actors/gorgon-group.md)
  - [Operation Comando](../actors/operation-comando.md)
  - [RevengeHotels](../actors/revengehotels.md)
  - [TA2541](../actors/ta2541.md)
  - [TA558](../actors/ta558.md)
- **[Warzone RAT](../tools/warzone-rat.md)**: used by **6** threat actors.
  Other groups using this tool:
  - [Blind Eagle](../actors/blind-eagle.md)
  - [Operation Armor Piercer](../actors/operation-armor-piercer.md)
  - [Sandworm Team, Iron Viking, Voodoo Bear](../actors/sandworm-team-iron-viking-voodoo-bear.md)
  - [Tomiris](../actors/tomiris.md)
  - [YoroTrooper](../actors/yorotrooper.md)
- **[Aggah](../tools/aggah.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2018-12', 'activity': 'Operation “Roma225”\nThe Cybaze-Yoroi ZLab researchers investigated a recent espionage malware implant weaponized to target companies in the Italian automotive sector. The malware was spread through well written phishing email trying to impersonate a senior partner of one of the major Brazilian business law firms: “Veirano Advogados”.\nhttps://yoroi.company/research/the-enigmatic-roma225-campaign/'}
- {'date': '2019-06', 'activity': 'The Evolution of Aggah: From Roma225 to the RG Campaign\nhttps://yoroi.company/research/the-evolution-of-aggah-from-roma225-to-the-rg-campaign/'}
- {'date': '2019-09', 'activity': 'During our threat monitoring activities, we discovered an interesting drop chain related to the well-known Aggah campaign\nhttps://yoroi.company/research/apt-or-not-apt-whats-behind-the-aggah-campaign/'}
- {'date': '2020-01', 'activity': 'Recently, during our Cyber Defence monitoring operations, we spotted other attack attempts directed to some Italian companies operating in the Retail sector.\nhttps://yoroi.company/research/aggah-how-to-run-a-botnet-without-renting-a-server-for-more-than-a-year/'}
- {'date': '2020-04', 'activity': 'Upgraded Aggah malspam campaign delivers multiple RATs\nhttps://blog.talosintelligence.com/2020/04/upgraded-aggah-malspam-campaign.html'}
- {'date': '2020-05', 'activity': 'During our Cyber Threat Intelligence monitoring we spotted new malicious activities targeting some Italian companies operating worldwide in the manufacturing sector, some of them also part of the automotive production chain.\nhttps://yoroi.company/research/cyber-criminal-espionage-operation-insists-on-italian-manufacturing/'}
- {'date': '2020-05', 'activity': 'In the past months since the Covid-19 outbreak, we have seen an enormous rise in mal-spam campaigns where hackers abuse the pandemic to try and claim victims. One such campaign that we spotted is a new variant of a unique malware loader named ‘Aggah’.\nhttps://www.deepinstinct.com/2020/05/25/aghast-at-aggah-teasing-security-controls-with-advanced-evasion-techniques/'}
- {'date': '2021-07', 'activity': 'Aggah Using Compromised Websites to Target Businesses Across Asia, Including Taiwan Manufacturing Industry\nhttps://www.anomali.com/blog/aggah-using-compromised-websites-to-target-businesses-across-asia-including-taiwan-manufacturing-industry'}
- {'date': '2021-10', 'activity': 'New Aggah Campaign Hijacks Clipboards to Replace Cryptocurrency Addresses\nhttps://www.riskiq.com/blog/external-threat-management/aggah-clipboard-hijack-crypto/'}
- {'date': '2022-06', 'activity': 'Operation “Red Deer”\nhttps://perception-point.io/blog/operation-red-deer/'}

## Countries
- [Unknown]

## Sectors
- Automotive
- Education
- Government
- Healthcare
- Hospitality
- Manufacturing
- Media
- Retail
- Technology

## References
- https://unit42.paloaltonetworks.com/aggah-campaign-bit-ly-blogspot-and-pastebin-used-for-c2-in-large-scale-campaign/

## Graph Relationships
- USES -> tool: `agent-tesla`
- USES -> tool: `aggah`
- USES -> tool: `nanocore-rat`
- USES -> tool: `njrat`
- USES -> tool: `revengerat`
- USES -> tool: `warzone-rat`
- RELATED_TO -> operation: `date-2018-12-activity-operation-roma225-nthe-cybaze-yoroi-zlab-researchers-investig-9b2e3691f0dc`
- RELATED_TO -> operation: `date-2019-06-activity-the-evolution-of-aggah-from-roma225-to-the-rg-campaign-nhttps-d0e574b45e81`
- RELATED_TO -> operation: `date-2019-09-activity-during-our-threat-monitoring-activities-we-discovered-an-inte-dcfc83bb323f`
- RELATED_TO -> operation: `date-2020-01-activity-recently-during-our-cyber-defence-monitoring-operations-we-sp-adedbfe592fa`
- RELATED_TO -> operation: `date-2020-04-activity-upgraded-aggah-malspam-campaign-delivers-multiple-rats-nhttps-c2977ee02428`
- RELATED_TO -> operation: `date-2020-05-activity-during-our-cyber-threat-intelligence-monitoring-we-spotted-ne-254853341be2`
- RELATED_TO -> operation: `date-2020-05-activity-in-the-past-months-since-the-covid-19-outbreak-we-have-seen-a-d8a04f803f79`
- RELATED_TO -> operation: `date-2021-07-activity-aggah-using-compromised-websites-to-target-businesses-across-b8bb0ab7b313`
- RELATED_TO -> operation: `date-2021-10-activity-new-aggah-campaign-hijacks-clipboards-to-replace-cryptocurren-9997ad2dbc22`
- RELATED_TO -> operation: `date-2022-06-activity-operation-red-deer-nhttps-perception-point-io-blog-operation-red-deer`
- TARGETS -> sector: `automotive`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `hospitality`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `media`
- TARGETS -> sector: `retail`
- TARGETS -> sector: `technology`
- OPERATES_IN -> country: `unknown`

