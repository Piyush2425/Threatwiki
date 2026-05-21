# NetTraveler, APT 21, Hammer Panda

## Aliases
- NetTraveler
- APT 21
- Hammer Panda
- TEMP.Zhenbao

## Description
(Kaspersky) Over the last few years, we have been monitoring a cyber-espionage campaign that has successfully compromised more than 350 high profile victims in 40 countries. The main tool used by the threat actors during these attacks is NetTraveler, a malicious program used for covert computer surveillance.

The name NetTraveler comes from an internal string which is present in early versions of the malware: NetTraveler Is Running! This malware is used by APT actors for basic surveillance of their victims. Earliest known samples have a timestamp of 2005, although references exist indicating activity as early as 2004. The largest number of samples we observed were created between 2010 and 2013.

The later group {{RedAlpha}} has infrastructure overlap with NetTraveler.

## Motivation
- Information theft and espionage

## Known Tools
- [PlugX](../tools/plugx.md) (used by 39 threat actors)
- [NetTraveler](../tools/nettraveler.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[PlugX](../tools/plugx.md)**: used by **39** threat actors.
  Other groups using this tool:
  - [APT 17, Deputy Dog, Elderwood, Sneaky Panda](../actors/apt-17-deputy-dog-elderwood-sneaky-panda.md)
  - [APT 20, Violin Panda](../actors/apt-20-violin-panda.md)
  - [APT 3, Gothic Panda, Buckeye](../actors/apt-3-gothic-panda-buckeye.md)
  - [APT 31, Judgment Panda, Zirconium](../actors/apt-31-judgment-panda-zirconium.md)
  - [APT 41](../actors/apt-41.md)
  - [AVIVORE](../actors/avivore.md)
  - [Axiom, Group 72](../actors/axiom-group-72.md)
  - [Barium](../actors/barium.md)
  - +30 more groups
- **[NetTraveler](../tools/nettraveler.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [TA459](../actors/ta459.md)

## Related Groups
- None

## Operations
- {'date': '2014-08', 'activity': 'NetTraveler Gets a Makeover for 10th Anniversary\nMost recently, the main focus of interest for cyber-espionage activities revolved around diplomatic (32%), government (19%), private (11%), military (9%), industrial and infrastructure (7%), airspace (6%), research (4%), activism (3%), financial (3%), IT (3%), health (2%) and press (1%).\nhttps://www.kaspersky.com/about/press-releases/2014_nettraveler-gets-a-makeover-for-10th-anniversary'}
- {'date': '2015-12', 'activity': 'Spear-Phishing Email Targets Diplomat of Uzbekistan\nUnit 42 recently identified a targeted attack against an individual working for the Foreign Ministry of Uzbekistan in China. A spear-phishing email was sent to a diplomat of the Embassy of Uzbekistan who is likely based in Beijing, China.\nhttps://unit42.paloaltonetworks.com/nettraveler-spear-phishing-email-targets-diplomat-of-uzbekistan/'}

## Countries
- China

## Sectors
- Defense
- Embassies
- Government
- Oil and gas
- Scientific research centers and institutes and Tibetan/Uyghur activists

## References
- https://www.kaspersky.com/about/press-releases/2013_kaspersky-lab-uncovers--operation-nettraveler--a-global-cyberespionage-campaign-targeting-government-affiliated-organizations-and-research-institutes
- https://www.proofpoint.com/us/threat-insight/post/nettraveler-apt-targets-russian-european-interests

## Graph Relationships
- USES -> tool: `nettraveler`
- USES -> tool: `plugx`
- RELATED_TO -> operation: `date-2014-08-activity-nettraveler-gets-a-makeover-for-10th-anniversary-nmost-recent-fe415051ce55`
- RELATED_TO -> operation: `date-2015-12-activity-spear-phishing-email-targets-diplomat-of-uzbekistan-nunit-42-b37e13d4a4d0`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `embassies`
- TARGETS -> sector: `government`
- TARGETS -> sector: `oil-and-gas`
- TARGETS -> sector: `scientific-research-centers-and-institutes-and-tibetan-uyghur-activists`
- OPERATES_IN -> country: `china`

