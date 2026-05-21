# Roaming Mantis

## Aliases
- MoqHao
- XLoader
- Wroba

## Description
(Kaspersky) The Roaming Mantis mobile banking trojan is roaming further afield than it ever has before. Recent analysis shows that the malware has rapidly evolved just in the past month. It’s now targeting Europe and the Middle East in addition to Asian countries. According to researchers, it’s following the cyber-zeitgeist by expanding its capabilities to include cryptomining (and iOS phishing).

Roaming Mantis is a mostly-mobile malware which this year has been spreading via DNS hijacking. Potential victims are typically redirected to a malicious webpage that distributes a trojanized application that pretends to be either Facebook or Chrome. Once installed manually by users, a trojan banker will execute.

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
- https://threatpost.com/roaming-mantis-swarms-globally-spawning-ios-phishing-cryptomining/132149/
- https://blog.trendmicro.com/trendlabs-security-intelligence/xloader-android-spyware-and-banking-trojan-distributed-via-dns-spoofing/
- https://blog.trendmicro.com/trendlabs-security-intelligence/a-look-into-the-connection-between-xloader-and-fakespy-and-their-possible-ties-with-the-yanbian-gang/
- https://research.checkpoint.com/2021/top-prevalent-malware-with-a-thousand-campaigns-migrates-to-macos/
- https://blog.malwarebytes.com/mac/2021/07/osx-xloader-hides-little-except-its-main-purpose-what-we-learned-in-the-installation-process/
- https://securelist.com/roaming-mantis-reaches-europe/105596/
- https://securelist.com/roaming-mantis-dns-changer-in-malicious-mobile-app/108464/
- https://www.mcafee.com/blogs/other-blogs/mcafee-labs/moqhao-evolution-new-variants-start-automatically-right-after-installation/

## Graph Relationships
- USES -> tool: `roaming-mantis`
- USES -> tool: `smsspy`
- RELATED_TO -> operation: `date-2018-02-activity-roaming-mantis-malware-is-designed-for-distribution-through-a-17a5e5be4770`
- RELATED_TO -> operation: `date-2018-05-activity-in-may-while-monitoring-roaming-mantis-aka-moqhao-and-xloader-4c29fe717200`
- RELATED_TO -> operation: `date-2018-09-activity-in-addition-they-have-started-using-web-crypto-mining-for-pc-e439d2a31305`
- RELATED_TO -> operation: `date-2019-02-activity-according-to-our-detection-data-new-variants-of-sagawa-apk-ty-f3c942c47040`
- RELATED_TO -> operation: `date-2019-06-activity-roaming-mantis-a-new-phishing-method-targets-a-japanese-mno-n-5bf86ce477b9`
- RELATED_TO -> operation: `date-2019-08-activity-the-mcafee-mobile-research-team-has-found-a-new-type-of-andro-c859fb3862cc`
- RELATED_TO -> operation: `date-2020-02-activity-the-group-s-attack-methods-have-improved-and-new-targets-cont-1fc3b5204782`
- RELATED_TO -> operation: `date-2020-06-activity-the-roamingmantis-group-s-expansion-to-european-apple-account-40fa998cfc3a`
- RELATED_TO -> operation: `date-2021-01-activity-roaming-mantis-amplifies-smishing-campaign-with-os-specific-a-658e2f634874`
- RELATED_TO -> operation: `date-2021-activity-roaming-mantis-reaches-europe-nhttps-securelist-com-roaming-mant-b8c3f0764d9a`
- RELATED_TO -> operation: `date-2022-activity-roaming-mantis-implements-new-dns-changer-in-its-malicious-mobil-f016d4fac8c3`
- RELATED_TO -> operation: `date-2022-07-activity-ongoing-roaming-mantis-smishing-campaign-targeting-france-nht-692c473abe30`
- OPERATES_IN -> country: `unknown`

## Used By Threat Actors (1)
- [Roaming Mantis](../actors/roaming-mantis.md)
