# Madi

## Aliases
- Mahdi

## Description
(Kaspersky) Kaspersky Lab and Seculert worked together to sinkhole the Madi Command & Control (C&C) servers to monitor the campaign. Kaspersky Lab and Seculert identified more than 800 victims located in Iran, Israel and select countries across the globe connecting to the C&Cs over the past eight months.  Statistics from the sinkhole revealed that the victims were primarily business people working on Iranian and Israeli critical infrastructure projects, Israeli financial institutions, Middle Eastern engineering students, and various government agencies communicating in the Middle East.

Common applications and websites that were spied on include accounts on Gmail, Hotmail, Yahoo! Mail, ICQ, Skype, Google+, and Facebook. Surveillance is also performed over integrated ERP/CRM systems, business contracts, and financial management systems.

## Motivation
- Information theft and espionage

## Known Tools
- [Madi](../tools/madi.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Madi](../tools/madi.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2012-07', 'activity': 'New and Improved Madi Spyware Campaign Continues\nMadi, the religiously-titled spyware that was discovered last week and thought to be dead, appears to be making a comeback, complete with updates.\nhttps://threatpost.com/new-and-improved-madi-spyware-campaign-continues-072512/76849/'}

## Countries
- Iran

## Sectors
- Education
- Engineering
- Financial
- Government
- Oil and gas
- Think Tanks

## References
- https://www.symantec.com/connect/blogs/madi-attacks-series-social-engineering-campaigns
- https://securelist.com/the-madi-campaign-part-i-5/33693/
- https://securelist.com/the-madi-campaign-part-ii-53/33701/

## Graph Relationships
- USES -> tool: `madi`
- RELATED_TO -> operation: `date-2012-07-activity-new-and-improved-madi-spyware-campaign-continues-nmadi-the-re-88ff15e95770`
- TARGETS -> sector: `education`
- TARGETS -> sector: `engineering`
- TARGETS -> sector: `financial`
- TARGETS -> sector: `government`
- TARGETS -> sector: `oil-and-gas`
- TARGETS -> sector: `think-tanks`
- OPERATES_IN -> country: `iran`

