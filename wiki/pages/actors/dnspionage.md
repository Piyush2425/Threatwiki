# DNSpionage

## Aliases
- None

## Description
(Talos) Cisco Talos recently discovered a new campaign targeting Lebanon and the United Arab Emirates (UAE) affecting .gov domains, as well as a private Lebanese airline company. Based on our research, it’s clear that this adversary spent time understanding the victims’ network infrastructure in order to remain under the radar and act as inconspicuous as possible during their attacks.

Based on this actor’s infrastructure and TTPs, we haven’t been able to connect them with any other campaign or actor that’s been observed recently. This particular campaign utilizes two fake, malicious websites containing job postings that are used to compromise targets via malicious Microsoft Office documents with embedded macros. The malware utilized by this actor, which we are calling “DNSpionage,” supports HTTP and DNS communication with the attackers.

Talos found a possible relationship between DNSpionage and {{OilRig, APT 34, Helix Kitten, Chrysene}}.

## Motivation
- Information theft and espionage

## Known Tools
- [DNSpionage](../tools/dnspionage.md) (used by 3 threat actors)
- [Karkoff](../tools/karkoff.md) (used by 2 threat actors)

## Threat Actor Interconnection Index
- **[DNSpionage](../tools/dnspionage.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Cold River](../actors/cold-river.md)
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
- **[Karkoff](../tools/karkoff.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)

## Related Groups
- None

## Operations
- {'date': '2019-04', 'activity': 'DNSpionage brings out the Karkoff\nhttps://blog.talosintelligence.com/2019/04/dnspionage-brings-out-karkoff.html'}

## Countries
- Iran

## Sectors
- Aviation
- Government
- Law enforcement
- Telecommunications
- Internet infrastructure

## References
- https://blog.talosintelligence.com/2018/11/dnspionage-campaign-targets-middle-east.html
- https://www.fireeye.com/blog/threat-research/2019/01/global-dns-hijacking-campaign-dns-record-manipulation-at-scale.html
- https://www.crowdstrike.com/blog/widespread-dns-hijacking-activity-targets-multiple-sectors/
- https://krebsonsecurity.com/tag/dnspionage/

## Graph Relationships
- USES -> tool: `dnspionage`
- USES -> tool: `karkoff`
- RELATED_TO -> operation: `date-2019-04-activity-dnspionage-brings-out-the-karkoff-nhttps-blog-talosintelligen-3fc094188092`
- TARGETS -> sector: `aviation`
- TARGETS -> sector: `government`
- TARGETS -> sector: `law-enforcement`
- TARGETS -> sector: `telecommunications`
- TARGETS -> sector: `internet-infrastructure`
- OPERATES_IN -> country: `iran`

