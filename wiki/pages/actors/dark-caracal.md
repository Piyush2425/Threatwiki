# Dark Caracal

## Aliases
- ATK 27
- TAG-CT3
- G0070

## Description
(Lookout) Lookout and Electronic Frontier Foundation (EFF) have discovered Dark Caracal, a persistent and prolific actor, who at the time of writing is believed to be administered out of a building belonging to the Lebanese General Security Directorate in Beirut. At present, we have knowledge of hundreds of gigabytes of exfiltrated data, in 21+ countries, across thousands of victims. Stolen data includes enterprise intellectual property and personally identifiable information. We are releasing more than 90 indicators of compromise (IOC) associated with Dark Caracal including 11 different Android malware IOCs; 26 desktop malware IOCs across Windows, Mac, and Linux; and 60 domain/IP based IOCs.

Dark Caracal targets include individuals and entities that a nation state might typically attack, including governments, military targets, utilities, financial institutions, manufacturing companies, and defense contractors. We specifically uncovered data associated with military personnel, enterprises, medical professionals, activists, journalists, lawyers, and educational institutions during this investigation. Types of data include documents, call records, audio recordings, secure messaging client content, contact information, text messages, photos, and account data.

## Motivation
- Information theft and espionage

## Known Tools
- [Bandook](../tools/bandook.md) (used by 3 threat actors)
- [FinFisher](../tools/finfisher.md) (used by 3 threat actors)
- [CrossRAT](../tools/crossrat.md) (used by 1 threat actors)
- [Pallas](../tools/pallas.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Bandook](../tools/bandook.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Operation Bandidos](../actors/operation-bandidos.md)
  - [Operation Manul](../actors/operation-manul.md)
- **[FinFisher](../tools/finfisher.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [BlackOasis](../actors/blackoasis.md)
  - [SandCat](../actors/sandcat.md)
- **[CrossRAT](../tools/crossrat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Pallas](../tools/pallas.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2012-01', 'activity': 'Operation “Dark Caracal”\nhttps://info.lookout.com/rs/051-ESQ-475/images/Lookout_Dark-Caracal_srr_20180118_us_v.1.0.pdf'}
- {'date': '2020', 'activity': 'During this past year, dozens of digitally signed variants of this once commodity malware started to reappear in the threat landscape, reigniting interest in this old malware family.\nhttps://research.checkpoint.com/2020/bandook-signed-delivered/'}
- {'date': '2024-06', 'activity': 'The evolution of Dark Caracal tools: analysis of a campaign featuring Poco RAT\nhttps://global.ptsecurity.com/analytics/pt-esc-threat-intelligence/the-evolution-of-dark-caracal-tools-analysis-of-a-campaign-featuring-poco-rat'}

## Countries
- Lebanon

## Sectors
- Defense
- Education
- Financial
- Government
- Healthcare
- Manufacturing
- Media
- Utilities
- activists, lawyers and journalists

## References
- https://info.lookout.com/rs/051-ESQ-475/images/Lookout_Dark-Caracal_srr_20180118_us_v.1.0.pdf
- https://www.dropbox.com/s/qjkcd56v3fhkjou/Whitepaper Dark Caracal Campaign.pdf?dl=0

## Graph Relationships
- USES -> tool: `bandook`
- USES -> tool: `crossrat`
- USES -> tool: `finfisher`
- USES -> tool: `pallas`
- RELATED_TO -> operation: `date-2012-01-activity-operation-dark-caracal-nhttps-info-lookout-com-rs-051-esq-475-8f33b5c0adfa`
- RELATED_TO -> operation: `date-2020-activity-during-this-past-year-dozens-of-digitally-signed-variants-of-thi-d2916e3427b9`
- RELATED_TO -> operation: `date-2024-06-activity-the-evolution-of-dark-caracal-tools-analysis-of-a-campaign-fe-e87cc78acce6`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `education`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `media`
- TARGETS -> sector: `utilities`
- TARGETS -> sector: `activists-lawyers-and-journalists`
- OPERATES_IN -> country: `lebanon`

