# FunnyDream

## Aliases
- None

## Description
(Bitdefender) The attackers used the backdoor prevalently as DLL files, but we observed an executable to be used as well. The files we found implement many persistence mechanisms, their droppers and loaders use many different file names for the payload, all of that suggesting that the backdoor is custom made.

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
- https://www.bitdefender.com/files/News/CaseStudies/study/379/Bitdefender-Whitepaper-Chinese-APT.pdf
- https://www.pwc.co.uk/cyber-security/pdf/pwc-cyber-threats-2020-a-year-in-retrospect.pdf
- https://nao-sec.org/2021/01/royal-road-redive.html
- https://insight-jp.nttsecurity.com/post/102glv5/pandas-new-arsenal-part-3-smanager

## Graph Relationships
- USES -> tool: `ccf32`
- USES -> tool: `chinoxy`
- USES -> tool: `filepak`
- USES -> tool: `filepakmonitor`
- USES -> tool: `funnydream`
- USES -> tool: `keyrecord`
- USES -> tool: `md-client`
- USES -> tool: `pcshare`
- USES -> tool: `screencap`
- USES -> tool: `tcpbridge`
- USES -> tool: `tcp-transfer`
- USES -> tool: `living-off-the-land`
- TARGETS -> sector: `government`
- OPERATES_IN -> country: `china`

## Used By Threat Actors (1)
- [FunnyDream](../actors/funnydream.md)
