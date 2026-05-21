# Moonstone Sleet

## Aliases
- Storm-1789
- Stressed Pungsan

## Description
(Microsoft) Moonstone Sleet is a threat actor behind a cluster of malicious activity that Microsoft assesses is North Korean state-aligned and uses both a combination of many tried-and-true techniques used by other North Korean threat actors and unique attack methodologies. When Microsoft first detected Moonstone Sleet activity, the actor demonstrated strong overlaps with Diamond Sleet ({{Lazarus Group, Hidden Cobra, Labyrinth Chollima}}), extensively reusing code from known Diamond Sleet malware like Comebacker and using well-established Diamond Sleet techniques to gain access to organizations, such as using social media to deliver trojanized software. However, Moonstone Sleet quickly shifted to its own bespoke infrastructure and attacks. Subsequently, Microsoft has observed Moonstone Sleet and Diamond Sleet conducting concurrent operations, with Diamond Sleet still utilizing much of its known, established tradecraft.

Moonstone Sleet has an expansive set of operations supporting its financial and cyberespionage objectives. These range from deploying custom ransomware to creating a malicious game, setting up fake companies, and using IT workers.

## Motivation
- Information theft and espionage
- Financial gain

## Known Tools
- None

## Threat Actor Interconnection Index
- None

## Related Groups
- None

## Operations
- {'date': '2024-07', 'activity': 'Stressed Pungsan: DPRK-aligned threat actor leverages npm for initial access\nhttps://securitylabs.datadoghq.com/articles/stressed-pungsan-dprk-aligned-threat-actor-leverages-npm-for-initial-access/'}
- {'date': '2024-08', 'activity': 'North Korea Still Attacking Developers via npm\nhttps://blog.phylum.io/north-korea-still-attacking-developers-via-npm/'}
- {'date': '2025-02', 'activity': 'Microsoft: North Korean hackers join Qilin ransomware gang\nhttps://www.bleepingcomputer.com/news/security/microsoft-north-korean-hackers-now-deploying-qilin-ransomware/'}

## Countries
- North Korea

## Sectors
- None

## References
- https://www.microsoft.com/en-us/security/blog/2024/05/28/moonstone-sleet-emerges-as-new-north-korean-threat-actor-with-new-bag-of-tricks/
- https://checkmarx.com/blog/a-new-north-korean-group-emerges-disrupting-the-open-source-ecosystem/

## Graph Relationships
- RELATED_TO -> operation: `date-2024-07-activity-stressed-pungsan-dprk-aligned-threat-actor-leverages-npm-for-309a9f8fddf0`
- RELATED_TO -> operation: `date-2024-08-activity-north-korea-still-attacking-developers-via-npm-nhttps-blog-ph-9468cdf9c62a`
- RELATED_TO -> operation: `date-2025-02-activity-microsoft-north-korean-hackers-join-qilin-ransomware-gang-nht-fb2e64c0aaa9`
- OPERATES_IN -> country: `north-korea`

