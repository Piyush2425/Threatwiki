# Winter Vivern

## Aliases
- UAC-0114
- TA473
- UNC4907
- TAG-70

## Description
(SentinelLabs) The Winter Vivern Advanced Persistent Threat (APT) is a noteworthy yet relatively underreported group that operates with pro-Russian objectives. DomainTools initially publicized the group in early 2021, naming it based on an initial command-and-control beacon URL string “wintervivern,” which is no longer in use. Subsequently, Lab52 shared additional analysis several months later, identifying new activity associated with Winter Vivern.

The group has avoided public disclosure since then, until recent attacks targeting Ukraine. A part of a Winter Vivern campaign was reported in recent weeks by the Polish CBZC, and then the Ukraine CERT as UAC-0114. In this activity, CERT-UA and the CBZC collaborated on the release of private technical details which assisted in our research to identify a wider set of activity on the threat actor, in addition to new victims and previously unknown specific technical details. Overall, we find that the Winter Vivern APT is a resource-limited but highly creative group that shows restraint in the scope of their attacks. Our analysis indicates that Winter Vivern activity aligns closely with global objectives that support the interests of Belarus and Russia’s governments.

Also see {{MoustachedBouncer}}.

## Motivation
- Information theft and espionage

## Known Tools
- [APERETIF](../tools/aperetif.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[APERETIF](../tools/aperetif.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2023 Early', 'activity': 'Exploitation is a Dish Best Served Cold: Winter Vivern Uses Known Zimbra Vulnerability to Target Webmail Portals of NATO-Aligned Governments in Europe\nhttps://www.proofpoint.com/us/blog/threat-insight/exploitation-dish-best-served-cold-winter-vivern-uses-known-zimbra-vulnerability'}
- {'date': '2023-07', 'activity': 'Zimbra 0-day used to target international government organizations\nhttps://blog.google/threat-analysis-group/zimbra-0-day-used-to-target-international-government-organizations/'}
- {'date': '2023-10', 'activity': 'Winter Vivern exploits zero-day vulnerability in Roundcube Webmail servers\nhttps://www.welivesecurity.com/en/eset-research/winter-vivern-exploits-zero-day-vulnerability-roundcube-webmail-servers/'}
- {'date': '2023-10', 'activity': 'Russia-Aligned TAG-70 Targets European Government and Military Mail Servers in New Espionage Campaign\nhttps://go.recordedfuture.com/hubfs/reports/cta-2024-0217.pdf'}

## Countries
- [Unknown]

## Sectors
- Defense
- Government

## References
- https://www.sentinelone.com/labs/winter-vivern-uncovering-a-wave-of-global-espionage/
- https://www.domaintools.com/resources/blog/winter-vivern-a-look-at-re-crafted-government-maldocs/
- https://lab52.io/blog/winter-vivern-all-summer/

## Graph Relationships
- USES -> tool: `aperetif`
- RELATED_TO -> operation: `date-2023-early-activity-exploitation-is-a-dish-best-served-cold-winter-vivern-uses-b4aa732ddea3`
- RELATED_TO -> operation: `date-2023-07-activity-zimbra-0-day-used-to-target-international-government-organiza-907a0677acbf`
- RELATED_TO -> operation: `date-2023-10-activity-winter-vivern-exploits-zero-day-vulnerability-in-roundcube-we-357fa1d1b02b`
- RELATED_TO -> operation: `date-2023-10-activity-russia-aligned-tag-70-targets-european-government-and-militar-ffba62a6b134`
- TARGETS -> sector: `defense`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `unknown`

