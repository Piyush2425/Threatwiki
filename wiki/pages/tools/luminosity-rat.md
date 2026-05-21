# Luminosity RAT

## Aliases
- LuminosityLink

## Description
(Proofpoint) The stated purpose of LuminosityLink is ostensibly benign: 'LuminosityLink allows system administrators to manage a large amount of computers concurrently. Our product is ideal for business owners, educational institutions, and Windows system administrators.'

Analysis upon install, however, reveals a very aggressive key logger that injects its code in almost every running process on the computer, and multiple attempts are made if not initially successful. This 'injection' behavior is aggressive even by the standard of the {{Zeus}} family: very few malware families exhibit such an aggressive behavior, and it is particularly unusual to observe this in key loggers, even commercial ones. We have observed LuminosityLink being used to download additional payloads. It is possible that the actors involved here are using LuminosityLink as a platform to collect information from the victim, and using that information to decide whether to deploy more sophisticated malware at high-value targets.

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
- https://www.proofpoint.com/us/threat-insight/post/Light-After-Dark
- https://krebsonsecurity.com/2018/07/luminositylink-rat-author-pleads-guilty/
- http://malwarenailed.blogspot.com/2016/07/luminosity-rat-re-purposed.html
- https://researchcenter.paloaltonetworks.com/2018/02/unit42-rat-trapped-luminositylink-falls-foul-vermin-eradication-efforts/
- https://researchcenter.paloaltonetworks.com/2016/07/unit42-investigating-the-luminositylink-remote-access-trojan-configuration/
- https://umbrella.cisco.com/blog/2017/01/18/finding-the-rats-nest/
- https://www.proofpoint.com/sites/default/files/proofpoint-operation-transparent-tribe-threat-insight-en.pdf

## Graph Relationships
- None

## Used By Threat Actors (4)
- [LazyScripter](../actors/lazyscripter.md)
- [Sima](../actors/sima.md)
- [TA2541](../actors/ta2541.md)
- [Transparent Tribe, APT 36](../actors/transparent-tribe-apt-36.md)
