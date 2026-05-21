# Ferocious Kitten

## Aliases
- G0137

## Description
(Kaspersky) Ferocious Kitten is an APT group that has been active against Persian-speaking individuals since 2015 and appears to be based in Iran. Although it has been active over a large timespan, the group has mostly operated under the radar and, to the best of our knowledge, has not been covered by security researchers. It only recently attracted attention when a lure document was uploaded to VirusTotal and was brought to public knowledge by researchers on Twitter. Subsequently, one of its implants was analyzed by a Chinese intelligence firm. We have been able to expand some of the findings on the group and provide insights on additional variants. The malware dropped from the aforementioned document is dubbed MarkiRAT and is used to record keystrokes and clipboard content, provide file download and upload capabilities as well as the ability to execute arbitrary commands on the victim’s machine. We were able to trace the implant back to at least 2015, along with variants intended to hijack the execution of the Telegram and Chrome applications as a persistence method. Interestingly, some of the TTPs used by this threat actor are reminiscent of other groups operating in the domain of dissident surveillance. For example, it used the same C2 domains across its implants for years, which was witnessed in the activity of {{Domestic Kitten}}. In the same vein, the Telegram execution hijacking technique observed in this campaign by Ferocious Kitten was also observed being used by {{Rampant Kitten}}, as covered by Check Point. In our private report, we expand the details on these findings as well as provide analysis and mechanics of the MarkiRAT malware.

## Motivation
- Information theft and espionage

## Known Tools
- [MarkiRAT](../tools/markirat.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[MarkiRAT](../tools/markirat.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- None

## Countries
- Iran

## Sectors
- Persian-speaking individuals

## References
- https://securelist.com/apt-trends-report-q1-2021/101967/
- https://securelist.com/ferocious-kitten-6-years-of-covert-surveillance-in-iran/102806/

## Graph Relationships
- USES -> tool: `markirat`
- TARGETS -> sector: `persian-speaking-individuals`
- OPERATES_IN -> country: `iran`

