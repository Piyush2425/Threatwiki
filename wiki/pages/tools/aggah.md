# Aggah

## Aliases
- None

## Description
(DeepInstinct) Aggah is distributed by Microsoft Office documents with malicious VBA macros in them. In this campaign we have seen several PowerPoint presentations, some with Covid-19 related names, and others are invoices. The presentations are usually empty of content, besides a short and simple VBA macro that uses a StrReverse function to evade basic detection by AV products. Once opened it downloads the next stage of the malware via the “Shell” command.

## Motivation
- Unknown

## Known Tools
- None


## Related Groups
- None

## Operations
- None

## Countries
- Unknown

## Sectors
- None

## References
- https://www.deepinstinct.com/2020/05/25/aghast-at-aggah-teasing-security-controls-with-advanced-evasion-techniques/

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

## Used By Threat Actors (1)
- [Aggah](../actors/aggah.md)
