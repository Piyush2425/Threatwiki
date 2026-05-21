# Taidoor

## Aliases
- simbot

## Description
(FireEye) The Taidoor malware is traditionally delivered as an email attachment. If opened, the Taidoor malware is dropped onto the target’s system, and starts to beacon to a CnC server. Taidoor connects to its CnCs using HTTP, and the “GET” request has been consistent since 2008.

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
- https://www.fireeye.com/blog/threat-research/2013/09/evasive-tactics-taidoor-3.html
- https://www.trendmicro.de/cloud-content/us/pdfs/security-intelligence/white-papers/wp_the_taidoor_campaign.pdf
- http://contagiodump.blogspot.com/2011/10/sep-28-cve-2010-3333-manuscript-with.html
- https://www.nttsecurity.com/docs/librariesprovider3/resources/taidoor%E3%82%92%E7%94%A8%E3%81%84%E3%81%9F%E6%A8%99%E7%9A%84%E5%9E%8B%E6%94%BB%E6%92%83%E8%A7%A3%E6%9E%90%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88_v1
- https://us-cert.cisa.gov/ncas/analysis-reports/ar20-216a

## Graph Relationships
- USES -> tool: `dripion`
- USES -> tool: `taidoor`
- RELATED_TO -> operation: `date-2015-late-activity-taiwan-targeted-with-new-cyberespionage-back-door-trojan-nh-717ee1fb9869`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `china`

## Used By Threat Actors (1)
- [Taidoor](../actors/taidoor.md)
