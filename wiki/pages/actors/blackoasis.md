# BlackOasis

## Aliases
- G0063

## Description
BlackOasis is a Middle Eastern threat group that is believed to be a customer of Gamma Group. The group has shown interest in prominent figures in the United Nations, as well as opposition bloggers, activists, regional news correspondents, and think tanks. A group known by Microsoft as {{Neodymium}} is reportedly associated closely with BlackOasis operations, but evidence that the group names are aliases has not been identified.

## Motivation
- Information theft and espionage

## Known Tools
- [FinFisher](../tools/finfisher.md) (used by 3 threat actors)
- [Wingbird](../tools/wingbird.md) (used by 2 threat actors)
- [0-day-vulnerabilities-in-flash](../tools/0-day-vulnerabilities-in-flash.md) (used by 1 threat actors)

## Threat Actor Interconnection Index
- **[FinFisher](../tools/finfisher.md)**: used by **3** threat actors.
  Other groups using this tool:
  - [Dark Caracal](../actors/dark-caracal.md)
  - [SandCat](../actors/sandcat.md)
- **[Wingbird](../tools/wingbird.md)**: used by **2** threat actors.
  Other groups using this tool:
  - [Neodymium](../actors/neodymium.md)
- **[0-day-vulnerabilities-in-flash](../tools/0-day-vulnerabilities-in-flash.md)**: used by **1** threat actors.
  Other groups using this tool:
  - None

## Related Groups
- None

## Operations
- {'date': '2015-06', 'activity': 'Leveraging data from Kaspersky Security Network, we identified two other similar exploit chains used by BlackOasis in June 2015 which were zero days at the time. Those include CVE-2015-5119 and CVE-2016-0984, which were patched in July 2015 and February 2016 respectively.  These exploit chains also delivered FinSpy installation packages.\nhttps://securelist.com/blackoasis-apt-and-new-targeted-attacks-leveraging-zero-day-exploit/82732/'}
- {'date': '2016-05', 'activity': 'We first became aware of BlackOasis’ activities in May 2016, while investigating another Adobe Flash zero day. On May 10, 2016, Adobe warned of a vulnerability (CVE-2016-4117) affecting Flash Player 21.0.0.226 and earlier versions for Windows, Macintosh, Linux, and Chrome OS. The vulnerability was actively being exploited in the wild.'}
- {'date': '2017-09', 'activity': 'FireEye recently detected a malicious Microsoft Office RTF document that leveraged CVE-2017-8759, a SOAP WSDL parser code injection vulnerability. This vulnerability allows a malicious actor to inject arbitrary code during the parsing of SOAP WSDL definition contents.\nhttps://www.fireeye.com/blog/threat-research/2017/09/zero-day-used-to-distribute-finspy.html'}
- {'date': '2017-10', 'activity': 'On October 10, 2017, Kaspersky Lab’s advanced exploit prevention systems identified a new Adobe Flash zero day exploit used in the wild against our customers. The exploit was delivered through a Microsoft Office document and the final payload was the latest version of FinSpy malware.\nhttps://securelist.com/blackoasis-apt-and-new-targeted-attacks-leveraging-zero-day-exploit/82732/'}

## Countries
- [Middle East]

## Sectors
- Media
- Think Tanks
- activists and the UN

## References
- None

## Graph Relationships
- USES -> tool: `finfisher`
- USES -> tool: `wingbird`
- USES -> tool: `0-day-vulnerabilities-in-flash`
- RELATED_TO -> operation: `date-2015-06-activity-leveraging-data-from-kaspersky-security-network-we-identified-d70afe02b11e`
- RELATED_TO -> operation: `date-2016-05-activity-we-first-became-aware-of-blackoasis-activities-in-may-2016-wh-03d176288d56`
- RELATED_TO -> operation: `date-2017-09-activity-fireeye-recently-detected-a-malicious-microsoft-office-rtf-do-e456ede74061`
- RELATED_TO -> operation: `date-2017-10-activity-on-october-10-2017-kaspersky-lab-s-advanced-exploit-preventio-3108df01f213`
- TARGETS -> sector: `media`
- TARGETS -> sector: `think-tanks`
- TARGETS -> sector: `activists-and-the-un`
- OPERATES_IN -> country: `middle-east`

