# Infy, Prince of Persia

## Aliases
- Infy
- Prince of Persia
- Operation Mermaid
- APT-C-07

## Description
Since early 2013, we have observed activity from a unique threat actor group, which we began to investigate based on increased activities against human right activists in the beginning of 2015. In line5with other research on the campaign, released prior to publication of this document, we have adopted the name “Infy”, which is based on labels used in the infrastructure and its two families of malware agents.

Thanks to information we have been able to collect during the course of our research, such as characteristics of the group’s malware and development cycle, our research strongly supports the claim that the Infy group is of Iranian origin and potentially connected to the Iranian state. Amongst a backdrop of other incidents, Infy became one of the most frequently observed agents for attempted malware attacks against Iranian civil society beginning in late 2014, growing in use up to the February 2016 parliamentary election in Iran. After the conclusion of the parliamentary election, the rate of attempted intrusions and new compromises through the Infy agent slowed, but did not end. The trends witnessed in reports from recipients are reinforced through telemetry provided by design failures in more recent versions of the Infy malware.

## Motivation
- Information theft and espionage

## Known Tools
- [Infy](../tools/infy.md) (used by 1 threat actors)
- [Tonnerre](../tools/tonnerre.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[Infy](../tools/infy.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None
- **[Tonnerre](../tools/tonnerre.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2015-05', 'activity': 'In May 2015, Palo Alto Networks WildFire detected two e-mails carrying malicious documents from a genuine and compromised Israeli Gmail account, sent to an Israeli industrial organization. One e-mail carried a Microsoft PowerPoint file named “thanks.pps”, the other a Microsoft Word document named “request.docx”.\nhttps://unit42.paloaltonetworks.com/prince-of-persia-infy-malware-active-in-decade-of-targeted-attacks/'}
- {'date': '2017-02', 'activity': 'In February 2017, we observed an evolution of the “Infy” malware that we’re calling “Foudre” (“lightning”, in French). The actors appear to have learned from our previous takedown and sinkholing of their Command and Control (C2) infrastructure – Foudre incorporates new anti-takeover techniques in an attempt to avoid their C2 domains being sinkholed as we did in 2016.\nhttps://unit42.paloaltonetworks.com/unit42-prince-persia-ride-lightning-infy-returns-foudre/'}

## Countries
- Iran

## Sectors
- Government
- private sectors

## References
- https://www.blackhat.com/docs/us-16/materials/us-16-Guarnieri-Iran-And-The-Soft-War-For-Internet-Dominance-wp.pdf

## Graph Relationships
- USES -> tool: `infy`
- USES -> tool: `tonnerre`
- RELATED_TO -> operation: `date-2015-05-activity-in-may-2015-palo-alto-networks-wildfire-detected-two-e-mails-a2482f0289a6`
- RELATED_TO -> operation: `date-2017-02-activity-in-february-2017-we-observed-an-evolution-of-the-infy-malware-c98232c67edd`
- TARGETS -> sector: `government`
- TARGETS -> sector: `private-sectors`
- OPERATES_IN -> country: `iran`

