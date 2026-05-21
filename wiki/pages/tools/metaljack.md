# METALJACK

## Aliases
- denesRAT

## Description
(FireEye) The malware also loads shellcode in an additional resource, which contains the METALJACK payload. The shellcode performs a system survey to collect the victim's computer name and username and then appends those values to a URL string using libjs.inquirerjs[.]com. It then attempts to call out to the URL. If the callout is successful, the malware loads the METALJACK payload into memory.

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
- https://www.fireeye.com/blog/threat-research/2020/04/apt32-targeting-chinese-government-in-covid-19-related-espionage.html
- https://go.recordedfuture.com/hubfs/reports/cta-2020-1110.pdf
- https://ti.qianxin.com/blog/articles/coronavirus-analysis-of-global-outbreak-related-cyber-attacks/
- https://s.tencent.com/research/report/944.html
- https://www.secrss.com/articles/17900
- https://www.pwc.co.uk/cyber-security/pdf/pwc-cyber-threats-2020-a-year-in-retrospect.pdf
- https://m.threatbook.cn/detail/2527
- https://www.youtube.com/watch?v=ftjDH65kw6E
- https://blog.viettelcybersecurity.com/apt32-deobfuscation-arsenal-deobfuscating-mot-vai-loai-obfucation-toolkit-cua-apt32-phan-1/

## Graph Relationships
- None

## Used By Threat Actors (1)
- [APT 32, OceanLotus, SeaLotus](../actors/apt-32-oceanlotus-sealotus.md)
