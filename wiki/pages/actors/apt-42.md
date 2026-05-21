# APT 42

## Aliases
- GreenBravo

## Description
(Mandiant) Mandiant assesses with high confidence that APT42 is an Iranian state-sponsored cyber espionage group tasked with conducting information collection and surveillance operations against individuals and organizations of strategic interest to the Iranian government. We further estimate with moderate confidence that APT42 operates on behalf of the Islamic Revolutionary Guard Corps (IRGC) Intelligence Organization (IRGC-IO) based on targeting patterns that align with the organization's operational mandates and priorities.

Active since at least 2015, APT42 is characterized by highly targeted spear phishing and surveillance operations against individuals and organizations of strategic interest to Iran. The group’s operations, which are designed to build trust and rapport with their victims, have included accessing the personal and corporate email accounts of government officials, former Iranian policymakers or political figures, members of the Iranian diaspora and opposition groups, journalists, and academics who are involved in research on Iran. After gaining access, the group has deployed mobile malware capable of tracking victim locations, recording phone conversations, accessing videos and images, and extracting entire SMS inboxes.

APT42 has a demonstrated ability to alter its operational focus as Iran’s priorities evolve over time. We anticipate APT42 will continue to conduct cyber espionage operations in support of Iran’s strategic priorities in the long term based on their extensive operational history and imperviousness to public reporting and infrastructure takedowns.

The full published report covers APT42’s recent and historical activity dating back to at least 2015, the group’s tactics, techniques, and procedures, targeting patterns, and elucidates historical connections to {{Magic Hound, APT 35, Cobalt Illusion, Charming Kitten}}. APT42 partially coincides with public reporting on {{ITG18}}.

## Motivation
- Information theft and espionage

## Known Tools
- [Ghambar](../tools/ghambar.md) (used by 2 threat actors)
- [GORBLE](../tools/gorble.md) (used by 2 threat actors)
- [PINEFLOWER](../tools/pineflower.md) (used by 2 threat actors)
- [TAMECAT](../tools/tamecat.md) (used by 2 threat actors)
- [BROKEYOLK](../tools/brokeyolk.md) (used by 1 threat actors)
- [CHAIRSMACK](../tools/chairsmack.md) (used by 1 threat actors)
- [DOSTEALER](../tools/dostealer.md) (used by 1 threat actors)
- [MAGICDROP](../tools/magicdrop.md) (used by 1 threat actors)
- [POWERPOST](../tools/powerpost.md) (used by 1 threat actors)
- [SILENTUPLOADER](../tools/silentuploader.md) (used by 1 threat actors)
- [TABBYCAT](../tools/tabbycat.md) (used by 1 threat actors)
- [VBREVSHELL](../tools/vbrevshell.md) (used by 1 threat actors)
- [VINETHORN](../tools/vinethorn.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Ghambar](../tools/ghambar.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
- **[GORBLE](../tools/gorble.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [GreenCharlie](../actors/greencharlie.md)
- **[PINEFLOWER](../tools/pineflower.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Magic Hound, APT 35, Cobalt Illusion, Charming Kitten](../actors/magic-hound-apt-35-cobalt-illusion-charming-kitten.md)
- **[TAMECAT](../tools/tamecat.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [GreenCharlie](../actors/greencharlie.md)
- **[BROKEYOLK](../tools/brokeyolk.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[CHAIRSMACK](../tools/chairsmack.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[DOSTEALER](../tools/dostealer.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[MAGICDROP](../tools/magicdrop.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[POWERPOST](../tools/powerpost.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[SILENTUPLOADER](../tools/silentuploader.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[TABBYCAT](../tools/tabbycat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[VBREVSHELL](../tools/vbrevshell.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[VINETHORN](../tools/vinethorn.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2022-09', 'activity': 'Iran: State-Backed Hacking of Activists, Journalists, Politicians\nhttps://www.hrw.org/news/2022/12/05/iran-state-backed-hacking-activists-journalists-politicians'}
- {'date': '2024-02', 'activity': 'Iranian backed group steps up phishing campaigns against Israel, U.S.\nhttps://blog.google/threat-analysis-group/iranian-backed-group-steps-up-phishing-campaigns-against-israel-us/'}

## Countries
- Iran

## Sectors
- Education
- Government
- Healthcare
- Manufacturing
- Media
- Non-profit organizations
- Pharmaceutical
- Legal and professional services

## References
- https://www.mandiant.com/media/17826
- https://cloud.google.com/blog/topics/threat-intelligence/untangling-iran-apt42-operations

## Graph Relationships
- USES -> tool: `brokeyolk`
- USES -> tool: `chairsmack`
- USES -> tool: `dostealer`
- USES -> tool: `ghambar`
- USES -> tool: `gorble`
- USES -> tool: `magicdrop`
- USES -> tool: `pineflower`
- USES -> tool: `powerpost`
- USES -> tool: `silentuploader`
- USES -> tool: `tabbycat`
- USES -> tool: `tamecat`
- USES -> tool: `vbrevshell`
- USES -> tool: `vinethorn`
- RELATED_TO -> operation: `date-2022-09-activity-iran-state-backed-hacking-of-activists-journalists-politician-b432506975a1`
- RELATED_TO -> operation: `date-2024-02-activity-iranian-backed-group-steps-up-phishing-campaigns-against-isra-5956b48fdcd8`
- TARGETS -> sector: `education`
- TARGETS -> sector: `government`
- TARGETS -> sector: `healthcare`
- TARGETS -> sector: `manufacturing`
- TARGETS -> sector: `media`
- TARGETS -> sector: `non-profit-organizations`
- TARGETS -> sector: `pharmaceutical`
- TARGETS -> sector: `legal-and-professional-services`
- OPERATES_IN -> country: `iran`

