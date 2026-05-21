# DNSpionage

## Aliases
- Agent Drable
- AgentDrable

## Description
(Talos) Based on this actor's infrastructure and TTPs, we haven't been able to connect them with any other campaign or actor that's been observed recently. This particular campaign utilizes two fake, malicious websites containing job postings that are used to compromise targets via malicious Microsoft Office documents with embedded macros. The malware utilized by this actor, which we are calling 'DNSpionage,' supports HTTP and DNS communication with the attackers.

In a separate campaign, the attackers used the same IP to redirect the DNS of legitimate .gov and private company domains. During each DNS compromise, the actor carefully generated Let's Encrypt certificates for the redirected domains. These certificates provide X.509 certificates for TLS free of charge to the user. We don't know at this time if the DNS redirections were successful.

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
- https://blog.talosintelligence.com/2018/11/dnspionage-campaign-targets-middle-east.html
- https://www.us-cert.gov/ncas/alerts/AA19-024A
- https://blog-cert.opmd.fr/dnspionage-focus-on-internal-actions/
- https://www.zdnet.com/article/source-code-of-iranian-cyber-espionage-tools-leaked-on-telegram/
- https://www.fireeye.com/blog/threat-research/2019/01/global-dns-hijacking-campaign-dns-record-manipulation-at-scale.html
- https://www.lastline.com/labsblog/threat-actor-cold-river-network-traffic-analysis-and-a-deep-dive-on-agent-drable/
- https://blog.talosintelligence.com/2019/04/dnspionage-brings-out-karkoff.html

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

## Used By Threat Actors (3)
- [Cold River](../actors/cold-river.md)
- [DNSpionage](../actors/dnspionage.md)
- [OilRig, APT 34, Helix Kitten, Chrysene](../actors/oilrig-apt-34-helix-kitten-chrysene.md)
