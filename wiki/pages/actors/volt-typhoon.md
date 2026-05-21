# Volt Typhoon

## Aliases
- Vanguard Panda
- Bronze Silhouette
- Redfly
- Insidious Taurus
- VOLTZITE
- Dev-0391
- Storm-0391
- UNC3236
- UAT-5918
- UAT-7237

## Description
(Microsoft) Microsoft has uncovered stealthy and targeted malicious activity focused on post-compromise credential access and network system discovery aimed at critical infrastructure organizations in the United States. The attack is carried out by Volt Typhoon, a state-sponsored actor based in China that typically focuses on espionage and information gathering. Microsoft assesses with moderate confidence that this Volt Typhoon campaign is pursuing development of capabilities that could disrupt critical communications infrastructure between the United States and Asia region during future crises.

Volt Typhoon has been active since mid-2021 and has targeted critical infrastructure organizations in Guam and elsewhere in the United States. In this campaign, the affected organizations span the communications, manufacturing, utility, transportation, construction, maritime, government, information technology, and education sectors. Observed behavior suggests that the threat actor intends to perform espionage and maintain access without being detected for as long as possible. Microsoft is choosing to highlight this Volt Typhoon activity at this time because of our significant concern around the potential for further impact to our customers. Although our visibility into these threats has given us the ability to deploy detections to our customers, the lack of visibility into other parts of the actor’s activity compelled us to drive broader community awareness and further investigations and protections across the security ecosystem.

## Motivation
- Information theft and espionage

## Known Tools
- [Living off the Land](../tools/living-off-the-land.md) (used by 58 threat actors)
- [Impacket](../tools/impacket.md) (used by 17 threat actors)
- [FRP](../tools/frp.md) (used by 9 threat actors)

## Threat Actor Interconnection Index
- **[Living off the Land](../tools/living-off-the-land.md)**: used by **58** threat actors.
  Other groups using this tool:
  - [Antlion](../actors/antlion.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 29, Cozy Bear, The Dukes](../actors/apt-29-cozy-bear-the-dukes.md)
  - [APT 33, Elfin, Magnallium](../actors/apt-33-elfin-magnallium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [BlackTech, Circuit Panda, Radio Panda](../actors/blacktech-circuit-panda-radio-panda.md)
  - +49 more groups
- **[Impacket](../tools/impacket.md)**: used by **17** threat actors.
  Other groups using this tool:
  - [ALPHV, BlackCat Gang](../actors/alphv-blackcat-gang.md)
  - [Berserk Bear, Dragonfly 2.0](../actors/berserk-bear-dragonfly-2-0.md)
  - [Cadet Blizzard](../actors/cadet-blizzard.md)
  - [DEV-0270, Nemesis Kitten](../actors/dev-0270-nemesis-kitten.md)
  - [Energetic Bear, Dragonfly](../actors/energetic-bear-dragonfly.md)
  - [LightBasin](../actors/lightbasin.md)
  - [Mustang Panda, Bronze President](../actors/mustang-panda-bronze-president.md)
  - [Operation Ghostwriter](../actors/operation-ghostwriter.md)
  - +8 more groups
- **[FRP](../tools/frp.md)**: used by **9** threat actors.
  Other groups using this tool:
  - [ChamelGang](../actors/chamelgang.md)
  - [Dalbit](../actors/dalbit.md)
  - [Earth Lusca](../actors/earth-lusca.md)
  - [LightBasin](../actors/lightbasin.md)
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
  - [Parisite, Fox Kitten, Pioneer Kitten](../actors/parisite-fox-kitten-pioneer-kitten.md)
  - [TAG-38](../actors/tag-38.md)
  - [ToddyCat](../actors/toddycat.md)

## Related Groups
- None

## Operations
- {'date': '2021-06', 'activity': 'Chinese Cyberespionage Group BRONZE SILHOUETTE Targets U.S. Government and Defense Organizations\nhttps://www.secureworks.com/blog/chinese-cyberespionage-group-bronze-silhouette-targets-us-government-and-defense-organizations'}
- {'date': '2022-02', 'activity': 'Routers Roasting on an Open Firewall: the KV-botnet Investigation\nhttps://blog.lumen.com/routers-roasting-on-an-open-firewall-the-kv-botnet-investigation/'}
- {'date': '2023', 'activity': 'Hunting Active Threats in Littleton’s Grid with the Dragos Platform and OT Watch\nhttps://www.dragos.com/wp-content/uploads/2025/03/Dragos_Littleton_Electric_Water_CaseStudy.pdf'}
- {'date': '2023', 'activity': 'UAT-5918 targets critical infrastructure entities in Taiwan\nhttps://blog.talosintelligence.com/uat-5918-targets-critical-infra-in-taiwan/'}
- {'date': '2023-02', 'activity': 'Redfly: Espionage Actors Continue to Target Critical Infrastructure\nhttps://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/critical-infrastructure-attacks'}
- {'date': '2023-06', 'activity': 'Analysis of CVE-2023-27997 and Clarifications on Volt Typhoon Campaign\nhttps://www.fortinet.com/blog/psirt-blogs/analysis-of-cve-2023-27997-and-clarifications-on-volt-typhoon-campaign'}
- {'date': '2023-06', 'activity': 'Business as Usual: Falcon Complete MDR Thwarts Novel VANGUARD PANDA (Volt Typhoon) Tradecraft\nhttps://www.crowdstrike.com/blog/falcon-complete-thwarts-vanguard-panda-tradecraft/'}
- {'date': '2023-07', 'activity': "China's Volt Typhoon APT Burrows Deeper Into US Critical Infrastructure\nhttps://www.darkreading.com/vulnerabilities-threats/china-s-volt-typhoon-apt-burrows-us-critical-infrastructure"}
- {'date': '2023-12', 'activity': 'Volt Typhoon Compromises 30% of Cisco RV320/325 Devices in 37 Days\nhttps://resources.securityscorecard.com/research/volt-typhoon'}
- {'date': '2023-12', 'activity': 'KV-Botnet: Don’t call it a Comeback\nhttps://blog.lumen.com/kv-botnet-dont-call-it-a-comeback/'}
- {'date': '2024-06', 'activity': 'Taking the Crossroads: The Versa Director Zero-Day Exploitation\nhttps://blog.lumen.com/taking-the-crossroads-the-versa-director-zero-day-exploitation/'}
- {'date': '2024-06', 'activity': 'Chinese group accused of hacking Singtel in telecom attacks\nhttps://www.straitstimes.com/business/chinese-group-accused-of-hacking-singtel-in-telecom-attacks'}
- {'date': '2025-08', 'activity': 'UAT-7237 targets Taiwanese web hosting infrastructure\nhttps://blog.talosintelligence.com/uat-7237-targets-web-hosting-infra/'}

## Countries
- China

## Sectors
- Construction
- Education
- Energy
- Government
- Industrial
- IT
- Maritime and Shipbuilding
- Manufacturing
- Telecommunications
- Transportation
- Utilities

## References
- https://www.microsoft.com/en-us/security/blog/2023/05/24/volt-typhoon-targets-us-critical-infrastructure-with-living-off-the-land-techniques/
- https://www.securityweek.com/mandiant-intelligence-chief-raises-alarm-over-chinas-volt-typhoon-hackers-in-us-critical-infrastructure/
- https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-038a
- https://hub.dragos.com/hubfs/116-Datasheets/Dragos_IntelBrief_VOLTZITE_FINAL.pdf
- https://blog.barracuda.com/2024/03/14/volt-typhoon-future-war
- https://www.cisa.gov/sites/default/files/2024-03/Fact-Sheet-PRC-State-Sponsored-Cyber-Activity-Actions-for-Critical-Infrastructure-Leaders-508c.pdf
- https://www.reuters.com/technology/cybersecurity/fbi-says-chinese-hackers-preparing-attack-us-infrastructure-2024-04-18/
- https://therecord.media/china-accused-misusing-western-cybersecurity-research-volt-typhoon
- https://therecord.media/china-cyber-agency-claims-us-interference-volt-typhoon-research
- https://thehackernews.com/2024/10/china-accuses-us-of-fabricating-volt.html
- https://www.securityweek.com/china-admitted-to-us-that-it-conducted-volt-typhoon-attacks-report/
- https://therecord.media/china-typhoon-hackers-nsa-fbi-response

## Graph Relationships
- USES -> tool: `frp`
- USES -> tool: `impacket`
- USES -> tool: `living-off-the-land`
- RELATED_TO -> operation: `date-2021-06-activity-chinese-cyberespionage-group-bronze-silhouette-targets-u-s-go-169abab68029`
- RELATED_TO -> operation: `date-2022-02-activity-routers-roasting-on-an-open-firewall-the-kv-botnet-investigat-7e6ea11b3c81`
- RELATED_TO -> operation: `date-2023-activity-hunting-active-threats-in-littleton-s-grid-with-the-dragos-platf-af15d71847be`
- RELATED_TO -> operation: `date-2023-activity-uat-5918-targets-critical-infrastructure-entities-in-taiwan-nhtt-0bf498ec49b2`
- RELATED_TO -> operation: `date-2023-02-activity-redfly-espionage-actors-continue-to-target-critical-infrastru-5d9a04eb0856`
- RELATED_TO -> operation: `date-2023-06-activity-analysis-of-cve-2023-27997-and-clarifications-on-volt-typhoon-d45d4ddd64a2`
- RELATED_TO -> operation: `date-2023-06-activity-business-as-usual-falcon-complete-mdr-thwarts-novel-vanguard-21e13de79b0f`
- RELATED_TO -> operation: `date-2023-07-activity-china-s-volt-typhoon-apt-burrows-deeper-into-us-critical-infr-f1c19d8e030a`
- RELATED_TO -> operation: `date-2023-12-activity-volt-typhoon-compromises-30-of-cisco-rv320-325-devices-in-37-4dcc95c76a3f`
- RELATED_TO -> operation: `date-2023-12-activity-kv-botnet-don-t-call-it-a-comeback-nhttps-blog-lumen-com-kv-b-729234ac16f1`
- RELATED_TO -> operation: `date-2024-06-activity-taking-the-crossroads-the-versa-director-zero-day-exploitatio-34021becbba9`
- RELATED_TO -> operation: `date-2024-06-activity-chinese-group-accused-of-hacking-singtel-in-telecom-attacks-n-161c025b532a`
- RELATED_TO -> operation: `date-2025-08-activity-uat-7237-targets-taiwanese-web-hosting-infrastructure-nhttps-f74bd2882f8d`
- TARGETS -> sector: `construction`
- TARGETS -> sector: `education`
- TARGETS -> sector: `energy`
- TARGETS -> sector: `government`
- TARGETS -> sector: `industrial`
- TARGETS -> sector: `it`
- TARGETS -> sector: `maritime-and-shipbuilding`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `transportation`
- TARGETS -> sector: `utilities`
- OPERATES_IN -> country: `china`

