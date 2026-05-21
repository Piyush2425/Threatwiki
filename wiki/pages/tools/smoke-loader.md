# Smoke Loader

## Aliases
- SmokeLoader
- Smoke
- Dofoil
- Sharik

## Description
The SmokeLoader family is a generic backdoor with a range of capabilities which depend on the modules included in any given build of the malware. The malware is delivered in a variety of ways and is broadly associated with criminal activity. The malware frequently tries to hide its C2 activity by generating requests to legitimate sites such as microsoft.com, bing.com, adobe.com, and others. Typically the actual Download returns an HTTP 404 but still contains data in the Response Body.

SmokeLoader, in addition to being used to download standalone coinminers, is available on underground markets with a built-in coinminer module for an additional fee.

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
- https://unit42.paloaltonetworks.com/analysis-of-smoke-loader-in-new-tsunami-campaign/
- https://cloudblogs.microsoft.com/microsoftsecure/2018/04/04/hunting-down-dofoil-with-windows-defender-atp/
- https://malwarebreakdown.com/2017/04/03/shadow-server-domains-leads-to-rig-exploit-kit-dropping-smoke-loader-which-downloads-neutrino-bot-aka-kasidet/
- https://blog.talosintelligence.com/2018/07/smoking-guns-smoke-loader-learned-new.html
- https://blog.malwarebytes.com/threat-analysis/2016/10/new-looking-sundown-ek-drops-smoke-loader-kronos-banker/
- https://info.phishlabs.com/blog/smoke-loader-adds-additional-obfuscation-methods-to-mitigate-analysis
- https://www.spamhaus.org/news/article/774/smoke-loader-improves-encryption-after-microsoft-spoils-its-campaign
- https://eternal-todo.com/blog/smokeloader-analysis-yulia-photo
- https://blog.malwarebytes.com/cybercrime/2018/01/fake-spectre-and-meltdown-patch-pushes-smoke-loader/
- https://blog.malwarebytes.com/threat-analysis/2016/08/smoke-loader-downloader-with-a-smokescreen-still-alive/
- https://int0xcc.svbtle.com/a-taste-of-our-own-medicine-how-smokeloader-is-deceiving-dynamic-configuration-extraction-by-using-binary-code-as-bait
- https://www.cert.pl/en/news/single/dissecting-smoke-loader/
- https://blog.badtrace.com/post/anti-hooking-checks-of-smokeloader-2018/
- http://www.intel471.com/blog/cobalt-strike-cybercriminals-trickbot-qbot-hancitor
- https://www.fortinet.com/blog/threat-research/smokeloader-using-old-vulnerabilities
- https://www.secureworks.com/blog/smoke-loader-drops-whiffy-recon-wi-fi-scanning-and-geolocation-malware
- https://therecord.media/surge-in-smokeloader-malware-attacks-targeting-ukrainian-financial-gov-orgs
- https://asec.ahnlab.com/en/60703/
- https://unit42.paloaltonetworks.com/unit-42-scpc-ssscip-uncover-smoke-loader-phishing/
- https://www.fortinet.com/blog/threat-research/sophisticated-attack-targets-taiwan-with-smokeloader
- https://therecord.media/alleged-smokeloader-operator-charged-in-vermont

## Graph Relationships
- None

## Used By Threat Actors (4)
- [Bamboo Spider, TA544](../actors/bamboo-spider-ta544.md)
- [Smoky Spider](../actors/smoky-spider.md)
- [TA516](../actors/ta516.md)
- [TA530](../actors/ta530.md)
